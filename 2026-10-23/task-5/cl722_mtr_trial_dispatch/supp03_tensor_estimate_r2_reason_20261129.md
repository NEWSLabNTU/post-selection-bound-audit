# Tensor counting correction

The first local calculation included the scalar `center_objects_type` in numeric tensor bytes. The reference request for 243 receipt 3103 explicitly skips that key, even though its stored dtype is `int64`. The revised counter validates the raw field shape and dtype, then applies the same exclusion to all totals. The revision changes the original arithmetic by eight bytes per sample and leaves the measured reference, field layout, counts, and comparisons intact. The first output and the original request are retained.
