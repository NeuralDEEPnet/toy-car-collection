# Steering trucks

The five monster trucks steer when they are pressed on one side. There are no extra parts: it is all in the shape of the bearing, `steer_bearing()` in [`../shared/garage.py`](../shared/garage.py).

**Status: CAD only.** The first Emberwing and Ironhorn printed and went together well with fixed axles. The steering has not been printed yet.

## How it works

1. At rest the body stands on a flat seat, 5 mm long, in the middle of each axle. It sits level and rolls straight.
2. Press on one side and the body tips over the end of that seat.
3. The rising end of the axle meets a ramp in the roof of its saddle, and can only go up by turning.
4. The front and rear ramps face each other. On the pressed side the wheels move closer together, so the truck turns that way.
5. Let go, and the weight of the body brings it back onto the seats.

## Numbers

| | Value | Status |
| --- | --- | --- |
| Body lean at full lock (`roll`) | 9° | **untested** |
| Axle turn when leant 9° | 7 to 12° each, by moving the finished parts in CAD | **untested** |
| Free play at rest | 3° each way, from the clearance | **untested** |
| Clearance round the axle (`STEER_GAP`) | 0.28 mm | **untested** |
| Straight pull that takes an axle out | about 40 N in PLA and 22 N in PETG, against 36 N and 20 N with fixed axles | calculation |

Both wheels are one piece with the axle, so in a turn they scrub a little. Expect wide, sliding curves on carpet and tighter ones on a smooth table.

The saddles are 4 mm long instead of 2.2 mm, because they carry the ramps. The track is 3 mm wider than before, which keeps the clips as long as they were and gives the turning wheels room.

## Check it

`python3 scripts/steer_check.py` moves each finished wheelset through each finished body and fails if anything touches on the way or the axle does not turn.

If a printed truck wanders at rest, lower `STEER_GAP`. If it does not steer, shorten `seat`. If it feels floppy, lengthen `seat`.
