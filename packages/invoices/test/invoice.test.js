const { invoiceNumber, isOverdue } = require("../src/invoice");

describe("invoiceNumber", () => {
  test("fills up with zeros", () => {
    expect(invoiceNumber(2026, 42)).toBe("2026-0042");
  });

  test("refuses number 0", () => {
    expect(() => invoiceNumber(2026, 0)).toThrow(RangeError);
  });
});

describe("isOverdue", () => {
  test("a week later", () => {
    expect(isOverdue("2026-11-30", "2026-12-07")).toBe(true);
  });

  test("a week earlier", () => {
    expect(isOverdue("2026-11-30", "2026-11-23")).toBe(false);
  });
});
