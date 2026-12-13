from typing import List
from collections import defaultdict
from math import *
from heapq import *
import datetime

class Solution:
    def reconcilePayment(self, payment: str, invoices: List[str], forgiveness: int) -> str:
        invs: dict[str: tuple[str, int]] = dict()
        seen_invs = set()
        seen_amt = set()
        
        for invoice in invoices:
            inv_id, date, amt = invoice.split(", ")
            seen_invs.add(inv_id)
            seen_amt.add(int(amt))
            invs[inv_id] = (date, int(amt))
        
        parts = payment.split(", ")
        payment_id = parts[0]
        amount = int(parts[1])
        memo = ", ".join(parts[2:])
        memotocompare = memo.upper()
        inv_id = ""
        
        if "PAYING FOR:" in memotocompare or "PAYING OFF:" in memotocompare:
            ind = memotocompare.find("INV")
            inv_id = memo[ind:].strip()
            if inv_id in seen_invs:
                return f"Payment {payment_id} paid {amount} for invoice {inv_id} due on {invs[inv_id][0]}"
            
        if amount in seen_amt:
            candidates = []
            for inv_id, value in invs.items():
                if value[1] == amount:
                    heappush(candidates, (value[0], value[1], inv_id))
            return f"Payment {payment_id} paid {amount} for invoice {candidates[0][2]} due on {candidates[0][0]}"
            
        
        if forgiveness > 0:
            candidates = []
            for inv_id, value in invs.items():
                if amount-forgiveness <= value[1] <= amount+forgiveness:
                    heappush(candidates, (value[0], value[1], inv_id))
            if len(candidates) != 0:
                return f"Payment {payment_id} paid {amount} for invoice {candidates[0][2]} due on {candidates[0][0]}"
            
        return f"Payment {payment_id} could not be matched to any invoice"
        

if __name__ == "__main__":
    sol = Solution()

    cases = [
        # Case 1: 混合大小寫 marker + 前面有其他文字與逗號 + ID 前後多餘空白（ID 優先於精準金額）
        (
            "pay_1, 100, March rent, Paying For:  INV-7 ",
            ["INV-7, 2026-03-01, 250", "INV-3, 2026-02-01, 100"],
            0,
            "Payment pay_1 paid 100 for invoice INV-7 due on 2026-03-01",
        ),
        # Case 2: 全大寫 paying off: + 冒號後無空白 + ID 大小寫必須精準保留
        (
            "pay_2, 500, PAYING OFF:Inv-AbC",
            ["inv-abc, 2026-01-01, 500", "Inv-AbC, 2026-05-01, 999"],
            0,
            "Payment pay_2 paid 500 for invoice Inv-AbC due on 2026-05-01",
        ),
        # Case 3: 有 marker 但該 ID 不存在 -> 退回 Tier 2 精準金額，並以最早到期日決勝
        (
            "pay_3, 200, paying for: INV-999",
            ["INV-1, 2026-04-01, 200", "INV-2, 2026-01-10, 200", "INV-3, 2025-12-31, 201"],
            5,
            "Payment pay_3 paid 200 for invoice INV-2 due on 2026-01-10",
        ),
        # Case 4: marker 後面只有空白（測會不會 IndexError）-> 退回 Tier 3 命中上界邊界
        (
            "pay_4, 150, paying off:   ",
            ["INV-1, 2026-03-01, 155"],
            5,
            "Payment pay_4 paid 150 for invoice INV-1 due on 2026-03-01",
        ),
        # Case 5: Tier 3 多張符合（含下界邊界）-> 比最早到期日，不是比金額最接近
        (
            "pay_5, 100, wire transfer",
            ["INV-1, 2026-05-01, 101", "INV-2, 2026-02-01, 95", "INV-3, 2026-01-01, 94"],
            5,
            "Payment pay_5 paid 100 for invoice INV-2 due on 2026-02-01",
        ),
        # Case 6: 超大 forgiveness（測 Tier 3 會不會因窮舉 range 而 TLE）
        (
            "pay_6, 50000000, bulk settlement",
            ["INV-A, 2026-06-01, 40000000", "INV-B, 2026-03-01, 60000000"],
            10000000,
            "Payment pay_6 paid 50000000 for invoice INV-B due on 2026-03-01",
        ),
        # Case 7: 三層皆未命中（超出 forgiveness 範圍 1 分）
        (
            "pay_7, 100, random note",
            ["INV-1, 2026-01-01, 106"],
            5,
            "Payment pay_7 could not be matched to any invoice",
        ),
    ]

    for i, (payment, invoices, forgiveness, expected) in enumerate(cases, 1):
        actual = sol.reconcilePayment(payment, invoices, forgiveness)
        assert actual == expected, f"Case {i} failed:\n  got:      {actual}\n  expected: {expected}"

    print("All 7 edge cases passed!")
