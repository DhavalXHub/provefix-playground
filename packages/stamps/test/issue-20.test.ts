import { describe, expect, it } from "vitest";
import { sortedValues } from "../src/values.ts";

describe("sortedValues bug test", () => {
  it("sorts numbers correctly from smallest to largest", () => {
    const input = [5, 100, 20];
    const result = sortedValues(input);
    expect(result).toEqual([5, 20, 100]); // will fail until bug is fixed
  });
});
