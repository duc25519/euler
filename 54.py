#!/usr/bin/env python
# coding: utf-8

# In[ ]:


from enum import Enum, IntEnum
from dataclasses import dataclass

CARD_VALUES = {str(i): i for i in range(10)} | {"T": 10, "J": 11, "Q": 12, "K": 13, "A": 14}

class HandValue(IntEnum):
    HighCard = 1
    OnePair = 2
    TwoPairs = 3
    ThreeOfAKind = 4
    Straight = 5
    Flush = 6
    FullHouse = 7
    FourOfAKind = 8
    StraightFlush = 9
    RoyalFlush = 10

@dataclass(frozen=True)
class HandResult:
    value: HandValue
    cards: list[int]


# In[11]:


def is_consecutive(l: list[int]) -> bool:
    for i in range(len(l) - 1):
        if l[i + 1] != l[i] + 1:
            return False
    return True

assert is_consecutive([4, 5, 6, 7, 8])
assert not is_consecutive([4, 5, 6, 7, 9])


# In[14]:


from collections import Counter

def hand_result(deck: list[str]) -> HandResult:
    assert all(len(i) == 2 for i in deck)
    values = [CARD_VALUES[i[0]] for i in deck]
    suits = [i[1] for i in deck]

    values_count = Counter(values)
    suits_count = Counter(suits)

    max_card = list(sorted(values, reverse=True))

    # the flushes
    if len(suits_count) == 1:
        if is_consecutive(values): 
            hand_value = HandValue.RoyalFlush \
                if values[0] == 10 else HandValue.StraightFlush
            return HandResult(hand_value, max_card)
        return HandResult(HandValue.Flush, max_card)

    # 4 of a kind
    if 4 in values_count.values():
        return HandResult(HandValue.FourOfAKind, max_card)

    # full house
    if len(values_count) == 2 and (3 in values_count.values() and 2 in values_count.values()):
        return HandResult(HandValue.FullHouse, max_card)

    return HandResult(HandValue.HighCard, max_card)

hand_result("3C 3D 3S 9S 9D".split())






# In[ ]:


}

