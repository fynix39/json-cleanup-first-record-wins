import os

PROGRAM = """// Keep the first record for each id, then sort by numeric id.
const fs = require("node:fs");

const inputRecords = JSON.parse(fs.readFileSync(0, "utf8"));

// One pass: index by id, and never replace an earlier record,
// so a later duplicate with different data is dropped whole.
const firstRecordById = new Map();
for (const record of inputRecords) {
  if (!firstRecordById.has(record.id)) {
    firstRecordById.set(record.id, record);
  }
}

// Compare without subtracting: the difference of two extreme
// safe-integer ids can itself leave the safe-integer range.
const uniqueRecords = [...firstRecordById.values()];
uniqueRecords.sort((left, right) =>
  left.id < right.id ? -1 : left.id > right.id ? 1 : 0);

process.stdout.write(JSON.stringify(uniqueRecords));
"""


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(PROGRAM)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
