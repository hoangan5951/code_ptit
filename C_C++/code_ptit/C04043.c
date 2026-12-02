#include <stdio.h>
#include <stdlib.h>

int cmp(const void *a, const void *b) {
    long long x = *(const long long *)a;
    long long y = *(const long long *)b;
    if (x < y) return -1;
    if (x > y) return 1;
    return 0;
}

int main() {
    int T;
    if (scanf("%d", &T) != 1) return 0;

    long long a[5005];
    while (T--) {
        int n;
        scanf("%d", &n);
        for (int i = 0; i < n; i++) {
            long long x;
            scanf("%lld", &x);
            a[i] = x * x;
        }

        qsort(a, n, sizeof(long long), cmp);

        int found = 0;
        for (int i = n - 1; i >= 2; i--) {
            int l = 0, r = i - 1;
            while (l < r) {
                long long sum = a[l] + a[r];
                if (sum == a[i]) {
                    found = 1;
                    break;
                } else if (sum < a[i]) {
                    l++;
                } else {
                    r--;
                }
            }
            if (found) break;
        }

        printf(found ? "YES\n" : "NO\n");
    }

    return 0;
}