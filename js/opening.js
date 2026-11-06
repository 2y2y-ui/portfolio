// 演出の台本。どのコマンドを、どの順で、どれだけ待って打つかを決める。

import { createCommandOutput } from "./commands.js";
import { content } from "./content.js";
import { getCurrentLanguage } from "./i18n.js";
import { sleep, typeText } from "./typing.js";

// 演出で使うコマンドとその出力は、Python がページ表示時に用意している。
export const openingEntries = content.openingEntries;

// 最後まで再生したら "completed"、中止されたら "aborted" を返す
export async function playOpening({ terminal, config, signal, onCommand }) {
  try {
    await sleep(config.initialDelayMs, signal);

    for (const [index, entry] of openingEntries.entries()) {
      const command = entry.input;
      if (index > 0) {
        terminal.showEmptyTypingLine();
        await sleep(config.betweenCommandsMs, signal);
      }

      terminal.setTypingActive(true);
      await typeText(command, {
        charDelayMs: config.charDelayMs,
        jitterMs: config.charJitterMs,
        signal,
        onChar: (char) => terminal.appendTypedCharacter(char),
      });
      await sleep(config.preEnterDelayMs, signal);
      terminal.setTypingActive(false);

      terminal.commitTypedCommand(command);
      onCommand(entry);

      // 出力は一瞬で出るものなので、1文字ずつではなく1行ずつ出す
      const output = createCommandOutput(entry.outputs[getCurrentLanguage()]);
      const container = terminal.appendOutputContainer(output);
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
export function estimateMaxOpeningDurationMs(config) {
  let total = config.initialDelayMs + config.handoffDelayMs;
  for (const [index, entry] of openingEntries.entries()) {
    if (index > 0) total += config.betweenCommandsMs;
    total += [...entry.input].length * (config.charDelayMs + config.charJitterMs);
    total += config.preEnterDelayMs;
    const lineCounts = Object.values(entry.outputs).map((output) => output.lines.length);
    total += Math.max(...lineCounts) * config.lineDelayMs;
  }
  return total;
}
