from dp_inventory import top_down, bottom_up

def demo():
    demand = [12, 9, 15, 7, 10, 6, 13, 8, 11, 9]
    H = 0.6
    P = 3.0
    F = 20.0
    C = 1.0
    I_MAX = 30
    INV0 = 5

    td_cost, td_policy = top_down(demand, I_MAX, H, P, F, C, inv0=INV0)
    bu_cost, bu_policy = bottom_up(demand, I_MAX, H, P, F, C, inv0=INV0)

    print("=== DEMANDA ===")
    print(demand)
    print("\n--- Top-down ---")
    print("total:", round(td_cost, 2))
    print("Política:", td_policy)

    print("\n--- Bottom-up ---")
    print("total:", round(bu_cost, 2))
    print("Política:", bu_policy)

    if abs(td_cost - bu_cost) < 1e-6 and td_policy == bu_policy:
        print("\nAs versões estão produzindo resultados iguais :).")
    else:
        print("\n As versões disponibilizadas estão diferentes :(.")

if __name__ == "__main__":
    demo()
