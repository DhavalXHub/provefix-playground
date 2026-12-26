/** Splits stamps into rows of `size`. The last row may be shorter. */
export function rows<T>(stamps: readonly T[], size: number): T[][] {
  if (size < 1) throw new RangeError("size must be at least 1");
  const result: T[][] = [];
  for (let start = 0; start + size <= stamps.length; start += size) {
    result.push(stamps.slice(start, start + size));
  }
  return result;
}
