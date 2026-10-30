// 演出の台本。どのコマンドを、どの順で、どれだけ待って打つかを決める。

import { runCommand } from "./commands.js";
import { sleep, typeText } from "./typing.js";

export const openingCommands = ["whoami", "ls projects"];

// 最後まで再生したら "completed"、中止されたら "aborted" を返す
export async function playOpening({ terminal, config, signal, onCommand }) {
  try {
    await sleep(config.initialDelayMs, signal);

    for (const [index, command] of openingCommands.entries()) {
      if (index > 0) {
        terminal.startLive();
        await sleep(config.betweenCommandsMs, signal);
      }

      terminal.setTyping(true);
      await typeText(command, {
        charDelayMs: config.charDelayMs,
        jitterMs: config.charJitterMs,
        signal,
        onChar: (char) => terminal.appendLiveChar(char),
      });
      await sleep(config.preEnterDelayMs, signal);
      terminal.setTyping(false);

      terminal.commitLive(command);
      onCommand(command);

      // 出力は一瞬で出るものなので、1文字ずつではなく1行ずつ出す
      const output = runCommand(command);
      const container = terminal.beginOutput(output);
      for (const line of output.lines) {
        await sleep(config.lineDelayMs, signal);
        container.append(line);
        terminal.scrollToBottom();
      }
    }

    await sleep(config.handoffDelayMs, signal);
    return "completed";
  } catch (error) {
    if (signal.aborted) return "aborted";
    throw error;
  }
}

// ゆらぎが最大のときの所要時間。config.maxTotalMs と比べて確認する
export function estimateMaxDurationMs(config) {
  let total = config.initialDelayMs + config.handoffDelayMs;
  for (const [index, command] of openingCommands.entries()) {
    if (index > 0) total += config.betweenCommandsMs;
    total += [...command].length * (config.charDelayMs + config.charJitterMs);
    total += config.preEnterDelayMs;
    total += runCommand(command).lines.length * config.lineDelayMs;
  }
  return total;
}
