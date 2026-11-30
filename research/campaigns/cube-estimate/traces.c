/* Enumerate admissible traces of a non-neighbour w of v on A = N(v), A in R(4,5,24).
   T (24-bit mask) is admissible iff |T| >= 7 and every independent 4-set of A meets T
   (an independent 4-set inside A \ T plus w would be an independent 5-set).
   (|T| >= 7 is implied by R(4,4)=18 and is kept as a cheap filter.)
   Input: one graph6 line on stdin (n = 24).  Output: one mask per line (decimal). */
#include <stdio.h>
#include <string.h>
int main(void) {
    char s[256]; if (!fgets(s, sizeof s, stdin)) return 1;
    int n = s[0] - 63, adj[24] = {0}, k = 0, len = strlen(s);
    if (n != 24) { fprintf(stderr, "n=%d\n", n); return 1; }
    int bits[400]; int nb = 0;
    for (int i = 1; i < len && s[i] >= 63; i++) for (int b = 5; b >= 0; b--) bits[nb++] = ((s[i] - 63) >> b) & 1;
    for (int j = 1; j < n; j++) for (int i = 0; i < j; i++) { if (bits[k]) { adj[i] |= 1 << j; adj[j] |= 1 << i; } k++; }
    static unsigned I4[20000]; int m = 0;
    for (int a = 0; a < n; a++) for (int b = a + 1; b < n; b++) if (!(adj[a] >> b & 1))
      for (int c = b + 1; c < n; c++) if (!(adj[a] >> c & 1) && !(adj[b] >> c & 1))
        for (int d = c + 1; d < n; d++) if (!(adj[a] >> d & 1) && !(adj[b] >> d & 1) && !(adj[c] >> d & 1))
          I4[m++] = (1u << a) | (1u << b) | (1u << c) | (1u << d);
    fprintf(stderr, "independent_4_sets=%d\n", m);
    long cnt = 0;
    for (unsigned T = 0; T < (1u << 24); T++) {
        if (__builtin_popcount(T) < 7) continue;
        int ok = 1; for (int i = 0; i < m; i++) if (!(I4[i] & T)) { ok = 0; break; }
        if (ok) { printf("%u\n", T); cnt++; }
    }
    fprintf(stderr, "traces=%ld\n", cnt); return 0;
}
