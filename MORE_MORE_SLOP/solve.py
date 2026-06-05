import math
import sys

n = 145250155447370344353870888401015974592661559909955657194062349051576757453750373310938499538118576127209340408048043693602215514967876600169261778200431419951533227102280428711747454779431497278463387996556706107388416076272864779157531665550206164393027053541953829062134576242029992760986764883293624744629
e = 13
ciphertexts = [
    95208265431986060060662342415964542540828312276941249431964277707202786675267508463676269612837268340937550186852046092903290091112189130382646985883827505089563621051728784272741696179541133840435124810454037108740243023881776657152658584098688447484693505692619652158162899576755312235597247860722005023729,
    18218548460641259733985896019556623152654406876398429755468094123381506763163674004931494483407203926843235868129633913185646136893613357647482059843841567896590016605553002913356247844565046203203677293296813314864488485628246247884695251512360306605696919516392118157684804555632691275617291545270629476766,
    139562897127791738873761677474608094806611275283915697812307415455820982167165815105470614433194275020310083306538547455600123753960901356189423166480524340805059345952103230400959866038255260363061158826182443400520453994501488295335511252886733799110535971319851293318043657426980744228588910867512643567494,
    112148368675645075274224912285799876248282254021015941196149119842300634758238043986390496249149301402391115027574483772801728268985992012476703475516681337484011346342651009582818410863476535965451737872479472024785611029898593400820640758453678347113539598536549700428029181533402489180173125875634597471724,
    104532433687022372131404816019710157524610092814141074875565353129162870414028469902392560326410356276314441404592778627914476350165505491203827027942953587795090913134738636239684596283875344260571606144698773768522707361012661535929977178896531725342096791587477205836557965530684348304854517886592159135864,
    25056291905100363580616168045890747184436937255407061840633921784854107539102926627677482893914320922558002198820382275177128555865529935468907296693184883388744700638009956888243446578918806013210995092879750213060296405080476173079215485126147649548100809529676464883692007161174797567532025339857097567238,
    49204726568460563815784173267093785850755731054085320308202938957644527605291863919056262237961151553509578531953856572887322134765872942412484755017165318073683057051276184419471003244495877647183782633221187027558308767865967680552730313846752095052698490159066715829851451918881407628872689528308801437404,
    81990214488807866279251798302023079020161218556404335319715008548816829051299500485627627820320953954864896458948403059866129165131662722301598741400271052427274373993364111176351750954974118977568808737891028614415796150210801825364613983717121935273546368707733895053494113217854498507202360248319684232847,
]

C0 = ciphertexts[0]
C3 = ciphertexts[3]
C4 = ciphertexts[4]
C7 = ciphertexts[7]

DELTA = (int.from_bytes(b'SLOP{', 'big') - int.from_bytes(b'CBC{', 'big')) * (256 ** 21)

def resultant_at_v(v, B_val, C_prev, C_curr):
    from math import comb
    v = v % n
    a = [0] * e
    minus_v = (-v) % n
    for k in range(e):
        ck = comb(e, k) * pow(B_val, k, n) % n * pow(minus_v, e-k, n) % n
        a[k] = (a[k] + ck) % n
    a[0] = (a[0] + pow(B_val, e, n) * C_prev - C_curr) % n
    
    M = [[0]*e for _ in range(e)]
    for col in range(e):
        for k in range(e):
            deg = k + col
            if deg < e:
                M[deg][col] = (M[deg][col] + a[k]) % n
            else:
                M[deg - e][col] = (M[deg - e][col] + a[k] * C_prev) % n
    
    mat = [row[:] for row in M]
    det = 1
    for col in range(e):
        pivot = -1
        for row in range(col, e):
            if mat[row][col] != 0:
                pivot = row
                break
        if pivot == -1:
            return 0
        if pivot != col:
            mat[col], mat[pivot] = mat[pivot], mat[col]
            det = (-det) % n
        det = det * mat[col][col] % n
        inv_piv = pow(mat[col][col], -1, n)
        for row in range(col+1, e):
            if mat[row][col] == 0:
                continue
            factor = mat[row][col] * inv_piv % n
            for c in range(col, e):
                mat[row][c] = (mat[row][c] - factor * mat[col][c]) % n
    return det

def poly_gcd(p, q, mod):
    while True:
        if all(c == 0 for c in q):
            lc = pow(p[-1], -1, mod)
            return [(c * lc) % mod for c in p]
        
        a = list(p)
        b = list(q)
        deg_a = len(a) - 1
        deg_b = len(b) - 1
        
        if deg_a < deg_b:
            p, q = q, p
            continue
            
        lc_b_inv = pow(b[-1], -1, mod)
        for i in range(deg_a - deg_b, -1, -1):
            coef = a[i + deg_b] * lc_b_inv % mod
            if coef == 0:
                continue
            for j in range(deg_b + 1):
                a[i + j] = (a[i + j] - coef * b[j]) % mod
        
        while len(a) > 1 and a[-1] == 0:
            a.pop()
        
        p, q = q, a

deg = e * e
num_points = deg + 1

xs = list(range(num_points))
ys1 = []
ys2 = []

print("Evaluating 170 points")
c1 = (pow(256, 125, n) - 1) % n
c2 = (pow(256, 126, n) - 1) % n

for F_test in xs:
    v1 = (F_test * c1) % n
    v2 = ((F_test + DELTA) * c2) % n
    
    val1 = resultant_at_v(v1, pow(256, 25, n), C0, C3)
    val2 = resultant_at_v(v2, pow(256, 26, n), C4, C7)
    
    ys1.append(val1)
    ys2.append(val2)
    if F_test % 20 == 0:
        print(f"  {F_test}/{num_points}")

def interpolate(ys):
    table = [y % n for y in ys]
    newton_coeffs = [table[0]]
    diffs = list(table)
    for k in range(1, num_points):
        new_diffs = [(diffs[i+1] - diffs[i]) % n for i in range(len(diffs)-1)]
        newton_coeffs.append(new_diffs[0])
        diffs = new_diffs
    
    result_poly = [0] * num_points
    ff = [1]
    
    for k in range(num_points):
        inv_k_fact = pow(math.factorial(k), -1, n)
        scale = newton_coeffs[k] * inv_k_fact % n
        for i, c in enumerate(ff):
            if i < num_points:
                result_poly[i] = (result_poly[i] + scale * c) % n
        new_ff = [0] * (len(ff) + 1)
        for i, c in enumerate(ff):
            new_ff[i] = (new_ff[i] + c * ((-k) % n)) % n
            new_ff[i+1] = (new_ff[i+1] + c) % n
        ff = new_ff
    
    while len(result_poly) > 1 and result_poly[-1] == 0:
        result_poly.pop()
    return result_poly

print("Interpolating")
h1 = interpolate(ys1)
h2 = interpolate(ys2)

print("Hitung GCD")
g = poly_gcd(h1, h2, n)
print("GCD degree:", len(g) - 1)
print("GCD:", g)

if len(g) == 2:
    F_ans = (-g[0] * pow(g[1], -1, n)) % n
    print("F_ans =", F_ans)
    try:
        print(F_ans.to_bytes(25, 'big'))
    except Exception as ex:
        print(ex)
