INF = 10**9

def period_cost(inv, q, demand, h, p, f, c):
    inv_after = inv + q - demand
    shortage = max(0, -inv_after)
    end_inv = max(0, inv_after)
    cost = (f if q > 0 else 0) + c * q + h * end_inv + p * shortage
    return cost, end_inv


def top_down(demand, max_inv, h, p, f, c, inv0=0):
    T = len(demand)
    memo = {}

    def dp(t, inv):
        if t == T:
            return 0
        if (t, inv) in memo:
            return memo[(t, inv)]
        best = INF
        cap = max_inv - inv
        for q in range(cap + 1):
            cost, inv_next = period_cost(inv, q, demand[t], h, p, f, c)
            val = cost + dp(t + 1, inv_next)
            if val < best:
                best = val
        memo[(t, inv)] = best
        return best

    policy = []
    inv = inv0
    total_cost = 0
    for t in range(T):
        best_q = 0
        best_val = INF
        cap = max_inv - inv
        for q in range(cap + 1):
            cost, inv_next = period_cost(inv, q, demand[t], h, p, f, c)
            val = cost + dp(t + 1, inv_next)
            if val < best_val:
                best_val = val
                best_q = q
                best_inv = inv_next
                best_cost = cost
        policy.append(best_q)
        inv = best_inv
        total_cost += best_cost
    return total_cost, policy


def bottom_up(demand, max_inv, h, p, f, c, inv0=0):
    T = len(demand)
    V = [[0] * (max_inv + 1) for _ in range(T + 1)]
    policy_table = [{} for _ in range(T)]

    for t in range(T - 1, -1, -1):
        d = demand[t]
        for inv in range(max_inv + 1):
            best = INF
            best_q = 0
            cap = max_inv - inv
            for q in range(cap + 1):
                cost, inv_next = period_cost(inv, q, d, h, p, f, c)
                val = cost + V[t + 1][inv_next]
                if val < best:
                    best = val
                    best_q = q
            V[t][inv] = best
            policy_table[t][inv] = best_q

    policy = []
    inv = inv0
    total_cost = 0
    for t in range(T):
        q = policy_table[t][inv]
        cost, inv_next = period_cost(inv, q, demand[t], h, p, f, c)
        total_cost += cost
        policy.append(q)
        inv = inv_next
    return total_cost, policy
