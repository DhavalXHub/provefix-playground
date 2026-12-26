import { expect, it } from "vitest";

import { rows } from "../src/sheet.ts";

it("keeps the last incomplete row", () => {
  expect(rows(["a", "b", "c", "d", "e"], 2)).toEqual([
    ["a", "b"],
    ["c", "d"],
    ["e"],
  ]);
});
