# 18:10 independent baseline for G21 (2026-12-19 Beijing)

Let K<k<=2K, c=k^3+j, |j|<=KY, 1<=Y<=K^(2/3). Count integer pairs (k,c) for which ||c^(5/3)||<=delta. Primality is not imposed. For K sufficiently large the different centers' bands are disjoint (center spacing at least 3K^2, width <=2K^(5/3)), though disjointness is not needed to count pairs. For delta<1/2 the integer cube root candidate b is unique.

On each c interval the phase f_m(c)=m*c^(5/3) has f_m''=(10/9)m*c^(-1/3) comparable to m/K with absolute constants. The second derivative bound over O(KY) integers gives O(KY sqrt(m/K)+sqrt(K/m)+1). Summing over O(K) centers gives |S_m| <= C(K^(3/2)Y sqrt(m)+K^(3/2)/sqrt(m)+K). Apply Erdos-Turan to the fractional parts from all bands (two arcs if split at 0); for positive integer H the count is O(delta K^2 Y+ K^2 Y/H+K^(3/2)Y sqrt(H)+K^(3/2)+K log(2H)). Choose H=floor(K^(1/3)). Thus N <= C(delta K^2Y+K^(5/3)Y+K^(3/2)).

Same prime gap under BHP at size K^15 implies |b^3-c^5|=O(K^(63/8)); factoring the difference gives |b-c^(5/3)|=O(K^(-17/8)) since the remaining factor is at least c^(10/3) >> K^10. Hence the stated integer superset is a genuine upper bound on prime-pair same-gap cases, with no RH assumption.

At Y=K^(2/3), bound O(K^(7/3)) versus O(K^(61/24)log^2 K) by substituting BHP T=K^(-1/8) into Astra's stated G21 estimate (TY=K^(13/24), bracket dominated by K^2 log^2 K). This comparison is of bounds, not an audit of G21's proof, and not a claim of global superiority or research priority. At narrow widths G18 exclusion is much stronger; G21 can also outperform this crude baseline at other widths. This neither excludes all pairs nor applies to two squares. To beat this baseline by Fourier methods, exploit inter-center phase cancellation or the simultaneous square condition rather than summing each band's absolute bound.

Sources: Erdos-Turan original https://users.renyi.hu/~p_erdos/1948-02.pdf ; Graham-Kolesnik https://doi.org/10.1017/CBO9780511661976 ; BHP https://doi.org/10.1112/plms/83.3.532 . 
