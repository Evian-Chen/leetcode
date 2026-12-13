from typing import List
from collections import defaultdict
from math import *
from heapq import *
import datetime
import re

class Solution:
    def validateBusinesses(self, csvData: str) -> List[str]:
        DESCRIPTOR_IGNORE = ["ONLINE STORE", "ECOMMERCE", "RETAIL", "SHOP", "GENERAL MERCHANDISE"]
        BUSINESE_IGNORE = ["THE", "INC", "INCORPORATED", "LLC", "LTD", "LIMITED", "CORP", "CORPORATION", "COMPANY", "CO"]
        
        result = []
        lines = csvData.split("\n")
        data = lines[1:]
        while data and data[-1].strip() == "":
            data.pop()
            
        for line in data:
            fields = [l.strip() for l in line.split(",")]
            if len(fields) == 0 or any(f == "" for f in fields):
                result.append(f"NOT VERIFIED: {fields[0]} | MISSING_FIELD")
                continue
            
            business_name, business_profile_name, full_statement_descriptor, short_statement_descriptor, url, product_description = fields
            
            if len(business_name) == 0 or len(business_profile_name) == 0 or len(full_statement_descriptor) == 0 or len(short_statement_descriptor) == 0 or len(url) == 0 or len(product_description) == 0:
                result.append(f"NOT VERIFIED: {business_name} | MISSING_FIELD")
                continue
            
            if len(full_statement_descriptor) > 31 or len(full_statement_descriptor) < 5:
                result.append(f"NOT VERIFIED: {business_name} | INVALID_DESCRIPTOR_LENGTH")
                continue
            
            if full_statement_descriptor.upper() in DESCRIPTOR_IGNORE:
                result.append(f"NOT VERIFIED: {business_name} | GENERIC_DESCRIPTOR")
                continue
            
            business_name_set = set()
            tokens = re.findall("[a-zA-Z]+", business_name)
            for t in tokens:
                if t.upper() not in BUSINESE_IGNORE:
                    business_name_set.add(t.upper())
                    
            business_profile_name_set = set()
            tokens = re.findall("[a-zA-Z]+", business_profile_name)
            for t in tokens:
                if t.upper() not in BUSINESE_IGNORE:
                    business_profile_name_set.add(t.upper())
                    
            if len(business_profile_name_set) == 0 or len(business_name_set) == 0:
                result.append(f"NOT VERIFIED: {business_name} | NAME_MISMATCH")
                continue
                    
            size = min(len(business_name_set), len(business_profile_name_set))
            count = 0
            if len(business_name_set) > len(business_profile_name_set):
                for t in business_profile_name_set:
                    if t in business_name_set:
                        count += 1
                        if count >= size / 2:
                            result.append(f"VERIFIED: {business_name} | OK")
                            break
                if count < size/2:
                    result.append(f"NOT VERIFIED: {business_name} | NAME_MISMATCH")
            else:
                for t in business_name_set:
                    if t in business_profile_name_set:
                        count += 1
                        if count >= size / 2:
                            result.append(f"VERIFIED: {business_name} | OK")
                            break
                if count < size/2:
                    result.append(f"NOT VERIFIED: {business_name} | NAME_MISMATCH")

        return result   
                
            
if __name__ == "__main__":
    sol = Solution()
    HEADER = "business_name,business_profile_name,full_statement_descriptor,short_statement_descriptor,url,product_description"

    cases = [
        # Case 1: 中間空行（應判 MISSING_FIELD）+ 結尾多個空行（應忽略）
        (
            f"{HEADER}\n"
            "Acme Labs,Acme,ACME LABS,Acme,acme.com,Tools\n"
            "\n"
            "Beta Cloud,Beta,BETA CLOUD,Beta,beta.com,Cloud\n\n",
            [
                "VERIFIED: Acme Labs | OK",
                "NOT VERIFIED:  | MISSING_FIELD",
                "VERIFIED: Beta Cloud | OK",
            ],
        ),
        # Case 2: full_statement_descriptor 長度邊界（trim 後 4 / 5 / 31 / 32 字元）
        (
            f"{HEADER}\n"
            "Alpha Co,Alpha,  ABCD  ,Al,a.com,Desc\n"
            "Bravo Co,Bravo,  ABCDE  ,Br,b.com,Desc\n"
            "Charlie Co,Charlie,1234567890123456789012345678901,Ch,c.com,Desc\n"
            "Delta Co,Delta,12345678901234567890123456789012,De,d.com,Desc",
            [
                "NOT VERIFIED: Alpha Co | INVALID_DESCRIPTOR_LENGTH",
                "VERIFIED: Bravo Co | OK",
                "VERIFIED: Charlie Co | OK",
                "NOT VERIFIED: Delta Co | INVALID_DESCRIPTOR_LENGTH",
            ],
        ),
        # Case 3: 黑名單大小寫、子字串不命中，以及 Part 2 優先於 Part 3（"shop" 長度只有 4）
        (
            f"{HEADER}\n"
            "Echo Tech,Echo,Online Store,Echo,e.com,Tech\n"
            "Foxtrot Tech,Foxtrot,  retail  ,Fox,f.com,Tech\n"
            "Golf Tech,Golf,shop,Golf,g.com,Tech\n"
            "Hotel Tech,Hotel,MY ONLINE STORE,Hotel,h.com,Tech",
            [
                "NOT VERIFIED: Echo Tech | GENERIC_DESCRIPTOR",
                "NOT VERIFIED: Foxtrot Tech | GENERIC_DESCRIPTOR",
                "NOT VERIFIED: Golf Tech | INVALID_DESCRIPTOR_LENGTH",
                "VERIFIED: Hotel Tech | OK",
            ],
        ),
        # Case 4: 符號切詞（- / & .）、忽略 INC/CORP、大小寫比對與奇數門檻（3 的一半是 1.5，1 不足）
        (
            f"{HEADER}\n"
            "North-Star Labs Inc.,north/star,NORTH STAR LABS,NSL,ns.com,SaaS\n"
            "A&B 24/7 Corp.,a-b,AB SERVICES,AB,ab.com,Ops\n"
            "Red-Blue Green Yellow,RED ORANGE PURPLE,RED BLUE CO,RB,rb.com,Colors",
            [
                "VERIFIED: North-Star Labs Inc. | OK",
                "VERIFIED: A&B 24/7 Corp. | OK",
                "NOT VERIFIED: Red-Blue Green Yellow | NAME_MISMATCH",
            ],
        ),
        # Case 5: 過濾忽略字後集合為空（雙空 / 單空）+ 重複 token 去重
        (
            f"{HEADER}\n"
            "The Company LLC,The Corp Inc.,THE COMPANY,The,the.com,Holding\n"
            "The Inc.,Alpha Labs,ALPHA LABS,Alpha,a.com,Tech\n"
            "Sun Sun Sun Moon Star,Sun Cloud Rain,SUN MOON CO,Sun,s.com,Solar",
            [
                "NOT VERIFIED: The Company LLC | NAME_MISMATCH",
                "NOT VERIFIED: The Inc. | NAME_MISMATCH",
                "NOT VERIFIED: Sun Sun Sun Moon Star | NAME_MISMATCH",
            ],
        ),
        # Case 6: 同時違反多項規則時，只回報第一個失敗的錯誤碼
        (
            f"{HEADER}\n"
            "   ,Different Name,RETAIL,Short,url.com,Desc\n"
            "One Two,Three Four,abc,Short,url.com,Desc\n"
            "One Two,Three Four,general merchandise,Short,url.com,Desc",
            [
                "NOT VERIFIED:  | MISSING_FIELD",
                "NOT VERIFIED: One Two | INVALID_DESCRIPTOR_LENGTH",
                "NOT VERIFIED: One Two | GENERIC_DESCRIPTOR",
            ],
        ),
    ]

    for i, (csv_data, expected) in enumerate(cases, 1):
        actual = sol.validateBusinesses(csv_data)
        assert actual == expected, f"Case {i} failed:\n  got:      {actual}\n  expected: {expected}"

    print("All 6 edge cases passed!")
