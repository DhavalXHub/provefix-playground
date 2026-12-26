import { describe, expect, it } from "vitest";

import { largestUpTo, sortedValues } from "../src/values.ts";

describe("sortedValues", () => {
  it("sorts and removes doubles", () => {
    expect(sortedValues([30, 10, 20, 10])).toEqual([10, 20, 30]);
  });

  it("does not change the list", () => {
    const values = [30, 10];
    sortedValues(values);
    expect(values).toEqual([30, 10]);
  });
});

describe("largestUpTo", () => {
  it("finds the largest that fits", () => {
    expect(largestUpTo([10, 50, 200], 85)).toBe(50);
  });

  it("finds nothing when all are too large", () => {
    expect(largestUpTo([50], 10)).toBeUndefined();
  });
});
