Construction: the weight-class array of Eq. 1 of Torres-Jimenez, Izquierdo-Marquez, Gonzalez-Gomez and Avila-George 2015 (MICAI, LNAI 9413) at t = 10, k = 29: all binary vectors of length 29 whose weight is (k - t + 1) j + (floor(t/2) mod (k - t + 1)) for some j >= 0, that is weight 5 or 25; C(29,5) + C(29,25) = 142,506 rows.
Built from: nothing
Program: python3 -c 'import itertools; k=29; [print(*[1 if i in S else 0 for i in range(k)]) for w in (5,25) for S in itertools.combinations(range(k), w)]' > CA_142506_10_29_2.txt
AI tools used: yes
