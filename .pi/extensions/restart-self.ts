/**
 * Lets the polish job's orchestrator replace itself with a fresh session, see
 * docs/polish-prompt.md. The new session runs in the same Pi process, so
 * pi-subagents hands the running agents over to it.
 *
 * It also wakes the orchestrator when its session has gone quiet, for example after a
 * failed request, because the job runs unattended.
 */

import { existsSync, readFileSync, statSync } from "node:fs";
import { join } from "node:path";
import type { ExtensionAPI, ExtensionContext } from "@earendil-works/pi-coding-agent";
import { Type } from "typebox";

const BOARD = "docs/polish-board.md";
const RUNNING = "Status: running";
const KICKOFF =
	"You are the orchestrator, continuing after a planned restart with an empty context. " +
	`Read docs/polish-prompt.md and ${BOARD}, then carry on from the board. Agents started ` +
	"before the restart are still running and now belong to you: compare the board with " +
	"subagent_status and git worktree list before launching anything. Don't redo the setup. Nobody is there to answer questions.";

const REMIND_PERCENT = 70;
const REMIND_AGAIN_EVERY = 5;
const TAKE_WORK = "Switch and take the work";
const MINUTE = 60_000;
const WAKE_AFTER_MINUTES = Number(process.env.RESTART_SELF_WAKE_MINUTES ?? 20);
const WAKE_UP =
	`Nothing has happened for ${WAKE_AFTER_MINUTES} minutes. Compare ${BOARD} with subagent_status. If agents are ` +
	"working normally, end your turn. Otherwise carry on with the next step of docs/polish-prompt.md. Nobody is " +
	"there to answer questions.";
const MIN_MINUTES_BETWEEN = 30;
const MAX_BOARD_AGE_MINUTES = 10;
// Lowered only to test a handover without filling a context first.
const MIN_PERCENT = Number(process.env.RESTART_SELF_MIN_PERCENT ?? 60);

// A new session loads this file again, so the time of the last restart lives outside it.
const shared = globalThis as { restartSelfLastAt?: number };

function percentUsed(ctx: ExtensionContext): number | undefined {
	return ctx.getContextUsage()?.percent ?? undefined;
}

/**
 * With agents running, pi-subagents asks whether to switch sessions and waits for a keypress.
 * Its setting for that is global to all projects, so answer that one question here instead,
 * and only while this extension is restarting. Every other prompt is untouched.
 */
async function takingOverAgents<T>(ctx: ExtensionContext, run: () => Promise<T>): Promise<T> {
	const ui = ctx.ui;
	const select = ui.select;
	ui.select = async (title, options, opts) =>
		title.startsWith("pi-subagents: switch sessions?") && options.includes(TAKE_WORK)
			? TAKE_WORK
			: select.call(ui, title, options, opts);
	try {
		return await run();
	} finally {
		ui.select = select;
	}
}

/** Other sessions opened in this repository during the job must be left alone. */
function isOrchestrator(ctx: ExtensionContext): boolean {
	return ctx.sessionManager.getBranch().some((entry) => {
		if (entry.type !== "message" || entry.message.role !== "user") return false;
		const { content } = entry.message;
		const text = typeof content === "string" ? content : content.map((c) => (c.type === "text" ? c.text : "")).join("");
		return text.includes("Read docs/polish-prompt.md and");
	});
}

/** The board stays in the repository after the job, and later sessions must not be told to restart. */
function jobRunning(ctx: ExtensionContext): boolean {
	const board = join(ctx.cwd, BOARD);
	return existsSync(board) && readFileSync(board, "utf8").includes(RUNNING);
}

/** Why a restart isn't allowed now, or undefined if it is. */
function refusal(ctx: ExtensionContext): string | undefined {
	const board = join(ctx.cwd, BOARD);
	if (!existsSync(board)) return `${BOARD} does not exist, so a new session would know nothing.`;
	if (!jobRunning(ctx)) return `${BOARD} does not say "${RUNNING}".`;
	if (Date.now() - statSync(board).mtimeMs > MAX_BOARD_AGE_MINUTES * MINUTE) {
		return `Bring ${BOARD} fully up to date first, then call this again.`;
	}
	const used = percentUsed(ctx);
	if (used !== undefined && used < MIN_PERCENT) {
		return `Only ${Math.round(used)}% of the context is used. Carry on.`;
	}
	const minutes = (Date.now() - (shared.restartSelfLastAt ?? 0)) / MINUTE;
	if (minutes < MIN_MINUTES_BETWEEN) {
		return `The last restart was ${Math.round(minutes)} minutes ago. Wait until ${MIN_MINUTES_BETWEEN} have passed.`;
	}
	return undefined;
}

export default function (pi: ExtensionAPI) {
	// Subagents load project extensions too, but must never replace themselves.
	if (process.env.PI_SUBAGENT_CHILD) return;

	let requested = false;
	let remindAt = REMIND_PERCENT;

	pi.registerCommand("restart-self", {
		description: "Continue the polish job in a fresh session that takes over the running agents",
		handler: async (_args, ctx) => {
			await ctx.waitForIdle();
			const parentSession = ctx.sessionManager.getSessionFile();
			const previous = shared.restartSelfLastAt;
			shared.restartSelfLastAt = Date.now();
			const result = await takingOverAgents(ctx, () =>
				ctx.newSession({
					parentSession,
					// Only this callback's own ctx is valid after the switch.
					withSession: async (fresh) => {
						await fresh.sendUserMessage(KICKOFF);
					},
				}),
			);
			if (result.cancelled) {
				shared.restartSelfLastAt = previous;
				pi.sendUserMessage("The restart was cancelled. Carry on in this session.");
			}
		},
	});

	pi.registerTool({
		name: "restart_self",
		label: "Restart Self",
		description:
			"For the polish job's orchestrator only: continue in a fresh session with an empty context, which " +
			`takes over all running agents. Bring ${BOARD} fully up to date first, since it is all the new ` +
			"session will know. Call it alone, as the last action of a turn.",
		parameters: Type.Object({}),
		async execute(_id, _params, _signal, _onUpdate, ctx) {
			const reason = refusal(ctx);
			if (reason) {
				return { content: [{ type: "text", text: `Not restarting. ${reason}` }], details: {} };
			}
			requested = true;
			return {
				content: [{ type: "text", text: "Restarting when this turn ends. Stop here and do nothing else." }],
				details: {},
				terminate: true,
			};
		},
	});

	// Tools can't replace the session, and Pi must be idle to do it.
	let wake: ReturnType<typeof setTimeout> | undefined;
	pi.on("agent_start", () => clearTimeout(wake));
	pi.on("session_shutdown", () => clearTimeout(wake));

	pi.on("agent_settled", (_event, ctx) => {
		clearTimeout(wake);
		if (!requested) {
			if (!isOrchestrator(ctx)) return;
			// Before the setup has written the board, the job counts as running too.
			wake = setTimeout(() => {
				if (!ctx.isIdle()) return;
				if (existsSync(join(ctx.cwd, BOARD)) && !jobRunning(ctx)) return;
				pi.sendUserMessage(WAKE_UP);
			}, WAKE_AFTER_MINUTES * MINUTE);
			wake.unref();
			return;
		}
		requested = false;
		pi.sendUserMessage("/restart-self", { expandPromptTemplates: true });
	});

	pi.on("turn_end", (_event, ctx) => {
		const used = percentUsed(ctx);
		if (requested || used === undefined || used < remindAt) return;
		if (!jobRunning(ctx) || !isOrchestrator(ctx)) return;
		remindAt = used + REMIND_AGAIN_EVERY;
		pi.sendMessage(
			{
				customType: "restart-self",
				content:
					`Your context is ${Math.round(used)}% full. At the next quiet moment, bring ${BOARD} fully up ` +
					"to date and call restart_self.",
				display: true,
			},
			{ deliverAs: "steer", triggerTurn: true },
		);
	});
}
