// 入力に対応する出力を、ページに埋め込んだ表（Python の create_command_table）から探す。
// 通信も画面の変更もしない。探し方は Python の create_command_output と同じにする。

// 表に自分で登録したキーだけを見る（"constructor" などを Object の既定の値と取り違えないため）
function findOwn(object, key) {
  return Object.hasOwn(object, key) ? object[key] : undefined;
}

// ひな形の印を入力に置き換える。replace は入力中の $& などを特別扱いするので、分割と結合で入れる
function fillPlaceholder(outputs, placeholder, value) {
  const filled = {};
  for (const [language, output] of Object.entries(outputs)) {
    filled[language] = {
      ...output,
      lines: output.lines.map((line) =>
        line.map((part) => ({ ...part, text: part.text.split(placeholder).join(value) })),
      ),
    };
  }
  return filled;
}

// 戻り値は { ja: 出力, en: 出力 }
export function findCommandOutputs(table, input) {
  const command = input.trim();
  const registered = findOwn(table.outputs, command);
  if (registered) return registered;

  // 「コマンド名 + 引数」。ls の表示どおり、引数の末尾に / が付いていてもよい
  const spaceIndex = command.indexOf(" ");
  if (spaceIndex !== -1) {
    const name = command.slice(0, spaceIndex);
    const argument = command.slice(spaceIndex + 1).trim();
    const notFound = findOwn(table.argumentNotFound, name);
    if (notFound && argument !== "") {
      const withoutSlash = argument.replace(/\/+$/, "");
      return findOwn(table.outputs, `${name} ${withoutSlash}`)
        ?? fillPlaceholder(notFound, table.placeholder, argument);
    }
  }

  return fillPlaceholder(table.notFound, table.placeholder, command);
}
