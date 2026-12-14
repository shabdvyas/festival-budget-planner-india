"""Festival Budget Planner India - category splits, per-guest cost, savings plan."""
FESTIVALS={
 "Diwali":{"decor":18,"sweets_food":25,"gifts":30,"clothes":15,"puja":5,"misc":7},
 "Holi":{"colours":15,"sweets_food":35,"clothes":10,"party":30,"misc":10},
 "Eid":{"sweets_food":30,"gifts_eidi":35,"clothes":20,"charity":10,"misc":5},
 "Christmas":{"decor":20,"sweets_food":30,"gifts":35,"clothes":10,"misc":5},
 "Raksha Bandhan":{"gifts":45,"sweets_food":25,"clothes":20,"misc":10},
}
def plan(festival,budget,guests=10,months_to_save=3,already_saved=0):
    split=FESTIVALS[festival]
    rows={k:round(budget*v/100) for k,v in split.items()}
    # fix rounding drift on the largest category
    drift=budget-sum(rows.values()); biggest=max(rows,key=rows.get); rows[biggest]+=drift
    remaining=max(0,budget-already_saved)
    monthly=round(remaining/max(1,months_to_save))
    return {"festival":festival,"budget":budget,"rows":rows,"per_guest":round(budget/max(1,guests)),
            "monthly_saving":monthly,"remaining":remaining}

def smart_cuts(rows,budget):
    tips=[]
    for k,v in rows.items():
        if v>budget*0.28: tips.append(f"{k} is {v/budget:.0%} of budget - a 15% cut saves Rs {round(v*0.15):,}.")
    tips.append("Buy sweets/decor 2-3 days early to avoid festival-day price hikes.")
    tips.append("Keep 5% buffer for last-minute guests and price changes.")
    return tips

if __name__=="__main__":
    for fest,budget,guests,saved in [("Diwali",25000,20,9000),("Holi",8000,15,2000),("Eid",15000,12,15000)]:
        p=plan(fest,budget,guests,months_to_save=3,already_saved=saved)
        print(f"\n{fest}: budget Rs {budget:,} | per guest Rs {p['per_guest']:,} | "
              f"save Rs {p['monthly_saving']:,}/month for 3 months (already saved Rs {saved:,})")
        for k,v in p["rows"].items(): print(f"  {k:14} Rs {v:>7,}  ({v/budget:.0%})")
        for t in smart_cuts(p["rows"],budget)[:2]: print(f"  tip: {t}")
