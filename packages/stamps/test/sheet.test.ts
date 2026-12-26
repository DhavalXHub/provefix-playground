import { expect, it } from "vitest";

import { rows } from "../src/sheet.ts";

it("splits into full rows", () => {
  expect(rows(["a", "b", "c", "d"], 2)).toEqual([
    ["a", "b"],
    ["c", "d"],
  ]);
});

it("gives no rows for no stamps", () => {
  expect(rows([], 3)).toEqual([]);
});

it("refuses an empty row", () => {
  expect(() => rows(["a"], 0)).toThrow(RangeError);
});
