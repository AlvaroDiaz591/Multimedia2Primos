def cofresango (N,K):
    S = N*(N+1)//2
    if S%K == 0:
        return "Si"
    else:
        return "No"
N,K = map(int, input().split())
print(cofresango(N,K))
 