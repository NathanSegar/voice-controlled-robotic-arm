# Calibration And Stepper Testing Notes

Source: `Stepper Testing/Joint Scale Factor Data.xlsx`

The workbook records stepper calibration/testing values for joints J1 through J5. The table below transcribes the worksheet values directly.

| Measurement | J1 | J2 | J3 | J4 | J5 |
| --- | ---: | ---: | ---: | ---: | ---: |
| Steps | 4100 | 1450 | 17200 | 1600 | 3500 |
| Angle (degrees) | 45.2 | 90 | 90 | 180 | 90 |
| Time (seconds) | 4.28 | 2 | 18 | 1.5 | 3.3 |
| Length mm | 230 | 221.124 | 127.5 | 95 | 41 |
| Limits (+steps ccw) | 5300 | 1450 | 25000 | 1600 | 4200 |
| Limits (-steps cw) | 17000 | -1450 | -25000 | -1600 | -4200 |

The workbook also includes a small joint-move command section for a table-corner pickup scenario. It records raw command rows across J1 through J5 plus a gripper-tip column:

| Row | J1 | J2 | J3 | J4 | J5 | Gripper tip |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Pick from table corner | 6000 | -4000 | -24000 | 500 | 2500 | 0 |
| Unlabeled move row | 0 | 0 | 0 | -500 |  | 0 |
| Unlabeled move row | 0 | -500 | 3000 | 0 | 0 | 0 |
| Unlabeled move row | 0 | 0 | 0 | 0 | 0 | 50 |
| Unlabeled move row | 6000 | 2000 | 0 | 0 | -500 | 0 |

## Interpretation Boundary

These values support calibration and test documentation only. The spreadsheet does not include enough evidence to claim final accuracy, repeatability, payload performance, safety margins, or production-ready motion limits. The limit rows should be treated as recorded spreadsheet values until validated against the physical system and control code.
