# Photon Math

Photon Math is arbitrary-precision math for another project of mine called "Photon"

The basic idea is that all functions are computed to the level of precision requested

If you want to know whether `sin(x) < 100` then you don't need to compute anything since sine never returns higher than 1

If you want to know whether `sin(x) > sin(y)` then you just need to compute the bounds until you have intervals which don't overlap