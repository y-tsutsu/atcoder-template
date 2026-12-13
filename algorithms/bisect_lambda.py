def bisect_ng_ok(s, e, is_ok):
    if not is_ok(e):
        return e + 1
    if is_ok(s):
        return s
    while e - s > 1:
        m = (e + s) // 2
        if is_ok(m):
            e = m
        else:
            s = m
    return e


def bisect_ok_ng(s, e, is_ok):
    if is_ok(e):
        return e
    if not is_ok(s):
        return s - 1
    while e - s > 1:
        m = (e + s) // 2
        if is_ok(m):
            s = m
        else:
            e = m
    return s


def kth_smallest(s, e, k, check):
    '''小さい方からk番目（1始まり）の値を整数の閉区間[s, e]で探す'''
    # 候補はすべて整数で，k番目の値が[s, e]に入ることが前提．
    # check(k)(x): x以下の個数がk個以上ならTrue．
    return bisect_ng_ok(s, e, check(k))


def kth_smallest_floor(s, e, k, check):
    '''小数を含む候補のk番目（1始まり）の床を整数の閉区間[s, e]で探す'''
    # k番目の値が存在し，その床が[s, e]に入ることが前提．
    # check(k)(x): x未満の個数がk個未満ならTrue．
    return bisect_ok_ng(s, e, check(k))


def example():
    # 整数版の配列からK番目の要素を探す
    a = [1, 1, 2, 2, 2, 3]  # ソートしてなくてもOK

    def check(k):
        def _inner(x):
            cnt = len([v for v in a if v <= x])  # x以下の個数
            return cnt >= k
        return _inner

    for i in range(1, len(a) + 1):
        print(kth_smallest(0, 9, i, check))

    # 小数を含む場合：K番目の値そのものではなく，床（切り捨て）を求める．
    a = [1, 1.5, 2, 2, 2.5, 3]

    def check_floor(k):
        def _inner(x):
            cnt = sum(v < x for v in a)  # x未満の個数．等しい値は含めない．
            return cnt < k  # K番目の値がx以上ならTrue．
        return _inner

    for i in range(1, len(a) + 1):
        print(kth_smallest_floor(1, 3, i, check_floor))


if __name__ == '__main__':
    example()
