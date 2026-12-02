#include <stdio.h>

#define MAX 2000005

int spf[MAX];
long long sum_pf[MAX];

void sieve() {
    // Khởi tạo Sàng SPF
    for (int i = 1; i < MAX; i++) {
        spf[i] = i;
    }
    for (int i = 2; i * i < MAX; i++) {
        if (spf[i] == i) {
            for (int j = i * i; j < MAX; j += i) {
                if (spf[j] == j) {
                    spf[j] = i;
                }
            }
        }
    }
    
    // Quy hoạch động tính tổng
    sum_pf[0] = 0;
    sum_pf[1] = 0;
    for (int i = 2; i < MAX; i++) {
        sum_pf[i] = spf[i] + sum_pf[i / spf[i]];
    }
}

int main() {
    sieve();
    int t;
    if (scanf("%d", &t) != 1) return 0;
    
    long long total = 0;
    int n;
    while (t--) {
        scanf("%d", &n);
        total += sum_pf[n];
    }
    
    printf("%lld\n", total);
    return 0;
}