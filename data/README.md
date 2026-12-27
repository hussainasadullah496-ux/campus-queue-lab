# Data provenance and limitations

`consolidated_observations.csv` is transcribed from the `Consolidated` worksheet in `Final_Experimental_Dataset.xlsx`. It contains six condition-level rows. EXP-01 to EXP-03 are inherited from a prior consolidated summary and their run mapping was not re-audited. EXP-04 has missing baseline evidence. EXP-05 and EXP-06 have CLI screenshot support, but exact times/settings remain inherited. The complete three-repetition plan was not completed.

Blank values mean unavailable, not zero. Nominal offered load is calculated from configured sender count, PDU size and interval; it is not a measured throughput value. Queue values are sampled interface readings, not a continuous peak. Reported output drops are not an end-to-end packet-loss percentage.
