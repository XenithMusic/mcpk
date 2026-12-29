from mcpk.semver import *

a = Semver.from_string("1.0.0")
b = Semver.from_string("1.0.1")
print(b > a)
print(a < b)
c = Semver.from_string("1.0.1-rc.1")
print(b > c)
print(c < b)
d = Semver.from_string("1.0.1-rc.a")
print(d > c)
print(c < d)
print(not c == d)
e = Semver.from_string("1.0.1-rc.a+1")
print(e == d)
print(not e != d)
f = Semver.from_string("1.1.0")
print(f > b)
print(not f < b)
g = Semver.from_string("1.1.1")
print(g > b)
print(not g < b)
h = Semver.from_string("2.0.0")
print(h > g)
print(not h < g)
i = Semver.from_string("2.0.0.0")
print(h == i) # superset; missing levels are assumed to be 0
print(not h != i)
try:
    j = Semver.from_string("a.b.c")
    print(False)
except SemverException:
    print(True)

examplesets = [
    [
        "1.0.0","1.0.1-rc.1","1.0.1-rc.a","1.0.1","1.1.0","1.1.1","2.0.0"
    ],
    [
        "1.9.0","1.10.0","1.11.0" # 2
    ],
    [
        "1.0.0-0.3.7","1.0.0-alpha","1.0.0-alpha.1","1.0.0-x.7.z.92","1.0.0-x-y-z.--" # 9
    ],
    [
        "1.0.0-alpha+001","1.0.0-beta+exp.sha.5114f85","1.0.0+21AF26D3----117B344092BD" # 10
    ],
    [
        "1.0.0","2.0.0","2.1.0","2.1.1" # 11.2
    ],
    [
        "1.0.0-alpha","1.0.0" # 11.3
    ],
    [
        "1.0.0-alpha","1.0.0-alpha.1","1.0.0-alpha.beta","1.0.0-beta","1.0.0-beta.2","1.0.0-beta.11","1.0.0-rc.1","1.0.0" # 11.4
    ]
]

for examples in examplesets:
    for i in range(len(examples)-1):
        vl = Semver.from_string(examples[i])
        vr = Semver.from_string(examples[i+1])
        print(f"{vl} < {vr} is {vl < vr}")
        print(f"{vl} <= {vr} is {vl <= vr}")
        print(f"{vr} > {vl} is {vr > vl}")
        print(f"{vr} >= {vl} is {vr >= vl}")