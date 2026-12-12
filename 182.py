#!/usr/bin/env python
# coding: utf-8

# https://pdf.sciencedirectassets.com/271538/1-s2.0-S0304397509X00356/1-s2.0-S0304397509006902/main.pdf?X-Amz-Security-Token=IQoJb3JpZ2luX2VjELL%2F%2F%2F%2F%2F%2F%2F%2F%2F%2FwEaCXVzLWVhc3QtMSJIMEYCIQCVEqWQkxB2NvzqHJCwsL0%2B1SZhWzm04tNNuWjcqN71RAIhAOu%2FSj8qjX7lKJ8jkA%2FBaUy3X5hcRycnNck4bOTIRSUAKrMFCHsQBRoMMDU5MDAzNTQ2ODY1IgxJ2w3bMGm4yXtWHUQqkAXj1Gzg2ZMQKHNk%2BIZ%2BsCW0rAOc6wTl%2FF4%2BKkXOI0PDHmHa3uhnDmJ%2FyAmIB7TbRYEvqiPqCmRaimDObI%2FyDqWr8bY9Od%2BReCaX0k1R8eL22MeUOTSjwby1Ssozq7zZRpfxisw5VK5jXVtmYtrJCTAvXc0ZQ%2FPqmr07lPEQ2r1d4o8Qy1hfdoias2m%2Fahcae%2FB9yjnHYYL0lbWn5LWJ66gsv4bx7mnAdb%2FMdR%2Fk7dcjygiA7ugsl3NyTa%2Faed3h2saWwc9v%2FaigeSn8PL4fWi3J1VzAM7rr1YZpQgsvOVhQtME%2FpEv%2FlmYHq8emAuR05C4BGNH6pdTBsA8d1Ebvosxqwf7YMqcYO2FH%2F0%2Fa5fxJKE0N1DErDBQOW7nF9MGgItpX0fmNQWiinc8NnzQ0qcsyNTgibLKJXAsdQoqgsCl7mXJZpmZX1Qhv31MpvdkZEok2doYfUyYqcrSfkunrcF6puAPQlkyS3kviBMw6Q7xYyOw7V3LB8UB85chSUvONd%2BuBu2M2t8ZACQVhenHzvQ8IiEvs2RSEJd930%2F6zYiGtQHZ51nvPISnGoqRL6rorcukBmYnYY3E8wE1Vh9On%2FPQPnogig5gD5C7TIEowRO8%2Fv3RKrkR%2FVYvl5RHD5nP96RVzWd4T6txJL6B9%2FNqTMvC2sl2AVReTwmZX9PO8XWme8YZmDVSJR4m75tUYixWxMqTGpEo1PQJAwM3Me5hcxyLtdsXlzpUKQ94RrG1HbPPmHj%2Bf2DbFZCTAZyjUcPpSp8onxkwODw92RYkjnq0nEg1wIABr3GIGl2LircETDaPEgGenKgjzRoJ%2Fk3nXHqCHHbhmZFAS2y7KHG3ePG%2B%2BICi7UHda%2B8qK59EOJ0fInhHHyjCbuKHXBjqwAb%2Fv%2BjcVmOgoeBcWnr%2ByVo4AYTaqQCcYh8%2Ftiyd9rw8%2FZr36giWG10DWsc34DPOSSet9wuOe6lrf0dMerlZzHQrHs6Urbf64VhgNMVK0bOAAjJhlhuGJJzkblErVhO0Q9p0wXDLBG7Hcm53pkeJeAGfvFtt1F8xBv8r1yEjpMAIs5AKzku3xeTYqjw5GkVQr750nC%2B%2FkCsWJO7HMQZr9Raz4PO0vljQ0%2BOpe0Gx3d5mr&X-Amz-Algorithm=AWS4-HMAC-SHA256&X-Amz-Date=20261102T101126Z&X-Amz-SignedHeaders=host&X-Amz-Expires=299&X-Amz-Credential=ASIAQ3PHCVTYXECNIVZR%2F20261102%2Fus-east-1%2Fs3%2Faws4_request&X-Amz-Signature=f05508ef4605e062cac05a439e0fd80bc1dc8fb175ebfa02571fc625cd99eb3b&hash=c718a6d4c122670a85b0e4f23cbaf80d66446bb83402223fc3eed8274dc337f3&host=68042c943591013ac2b2430a89b270f6af2c76d8dfd086a07176afe7c76c2c61&pii=S0304397509006902&tid=spdf-53d6a593-9cc0-4193-a39e-49471b353020&sid=0354cbd91944a748306996f36d436281c9a6gxrqa&type=client&tsoh=d3d3LnNjaWVuY2VkaXJlY3QuY29t&rh=d3d3LnNjaWVuY2VkaXJlY3QuY29t&ua=0c0d015a5a575503015b&rr=a5425ae94ba3b458&cc=vn

# The problem asks to evaluate the number of fixed points for the RSA equation $x^e \equiv x \pmod n$, with $n = pq$ with $p, q$ prime. With the paper above, the number of fixed points for $e$ is 
# 
# $$
# (1 + \gcd(e - 1, p - 1)) (1 + \gcd(e - 1, q - 1))
# $$
# 
# So we just iterate!

# In[8]:


from math import gcd

p = 19
q = 37

n = p * q
phi = (p - 1) * (q - 1)

for e in range(2, phi):
    if gcd(e, phi) == 1:
        # count
        t = 0
        for m in range(n):
            z = pow(m, e, n)
            if z == m: t += 1
        print(e, t)


# In[9]:


for e in range(2, phi):
    if gcd(e, phi) == 1:
        x = gcd(e - 1, p - 1)
        y = gcd(e - 1, q - 1)
        print(e, (1 + x) * (1 + y))


# In[11]:


from math import gcd

p = 1009
q = 3643

n = p * q
phi = (p - 1) * (q - 1)

d = {}

for e in range(2, phi):
    if gcd(e, phi) == 1:
        # count
        x = gcd(e - 1, p - 1)
        y = gcd(e - 1, q - 1)
        z   = (1 + x) * (1 + y)
        print(e, z)
        d[e] = z


# In[14]:


a = min(d.values())

z = 0
for k, v in d.items():
    if v == a:
        z += k
z


# In[ ]:




