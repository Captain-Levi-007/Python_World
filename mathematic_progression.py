# [Mathematic_progression](https://www.root-me.org/en/Challenges/Programming/?tri_co=date_publication)

import requests
import re


session = requests.Session()

resp = session.get("http://challenge01.root-me.org/programmation/ch1/")
html = resp.text

a =  int(re.search(r"\[\s*(-?\d+)\s*\+\s*U", html).group(1))
b = int(re.search(r"n\s*\*\s*(-?\d+)",html).group(1))
u0 = int(re.search(r"U<sub>0</sub>\s*=\s*(-?\d+)",html).group(1))
n = int(re.search(r"You must find U<sub>(-?\d+)",html).group(1))

Un = u0 + a*n + b*(n*(n-1)//2)

parameter = "ep1_v.php?result="

ans = session.get("http://challenge01.root-me.org/programmation/ch1/ep1_v.php",
                  params={"result": Un}
)

print(ans.text)
