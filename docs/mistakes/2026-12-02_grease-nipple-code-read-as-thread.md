# 2026-12-02 — A grease nipple code was read as a thread size

## What happened

The first version of the THK lubrication guide said the `SSR15XV` block has a port with an
M5×0.8 thread, and that PB107 is an M4×0.7 nipple. Both were wrong. PB1021B and PB107 are
drive-in nipples: smooth pins of Ø4 mm and Ø3 mm, pressed into a plain hole. THK's own drawing
(sheet A24-36) shows this, and so did the Indunorm catalogue page that Niels Bosmans sent. A
buyer who trusted the first version would have ordered fittings that do not screw into the block.

## Why it went wrong

The thread was guessed from a footnote: THK says its M5×0.8 nipples "can be used with products
that use PB1021B". We read "can replace" as "has the same thread", and did not open the
drawing of the nipple itself.

## Prevention rule

Before you name the thread of a lubrication port, read the drawing of the nipple that is fitted.
A nipple code is not a thread size, and a replacement part does not prove the port is threaded.

## Related

- [Log 2026-12-02: guide to greasing the THK SSR15XV block](../log/2026-12-02_thk-ssr-lubrication-guide.md)
- [`modules/thk/docs/lubrication.md`](../../modules/thk/docs/lubrication.md)
