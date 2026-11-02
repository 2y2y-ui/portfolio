// 初期化。各モジュールを組み立てるだけで、表示内容や描画の詳細は持たない。

import { config } from "./config.js";
import { createController } from "./controller.js";
import { applyLang } from "./i18n.js";
import { estimateMaxDurationMs } from "./opening.js";
import { createTerminal } from "./terminal.js";

const estimatedMs = estimateMaxDurationMs(config);
if (estimatedMs > config.maxTotalMs) {
  console.warn(`Opening may take ${estimatedMs}ms (limit: ${config.maxTotalMs}ms)`);
}

applyLang();
const terminal = createTerminal();
createController({ terminal, config }).start();
