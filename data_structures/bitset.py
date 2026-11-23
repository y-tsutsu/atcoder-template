class BitSet:
    def __init__(self, size, negative_index=False, value=0):
        self._min = -size if negative_index else 0
        self._max = size - 1
        self._size = self._max - self._min + 1
        self._value = value & ((1 << self._size) - 1)
        self._negative_index = negative_index

    def _get_arg_size(self):
        return self._size // 2 if self._negative_index else self._size

    def __lshift__(self, shift):
        return BitSet(self._get_arg_size(), self._negative_index, self._value << shift)

    def __rshift__(self, shift):
        return BitSet(self._get_arg_size(), self._negative_index, self._value >> shift)

    def __ilshift__(self, shift):
        self._value = (self._value << shift) & ((1 << self._size) - 1)
        return self

    def __irshift__(self, shift):
        self._value >>= shift
        return self

    def __or__(self, other):
        assert self._size == other._size and self._negative_index == other._negative_index
        return BitSet(self._get_arg_size(), self._negative_index, self._value | other._value)

    def __and__(self, other):
        assert self._size == other._size and self._negative_index == other._negative_index
        return BitSet(self._get_arg_size(), self._negative_index, self._value & other._value)

    def __xor__(self, other):
        assert self._size == other._size and self._negative_index == other._negative_index
        return BitSet(self._get_arg_size(), self._negative_index, self._value ^ other._value)

    def __ior__(self, other):
        assert self._size == other._size and self._negative_index == other._negative_index
        self._value |= other._value
        return self

    def __iand__(self, other):
        assert self._size == other._size and self._negative_index == other._negative_index
        self._value &= other._value
        return self

    def __ixor__(self, other):
        assert self._size == other._size and self._negative_index == other._negative_index
        self._value ^= other._value
        return self

    def __getitem__(self, i):
        assert self._min <= i <= self._max
        return (self._value >> (i - self._min)) & 1

    def __setitem__(self, i, b):
        assert self._min <= i <= self._max and b in (0, 1)
        p = i - self._min
        self._value = (self._value | (1 << p)) if b else (self._value & ~(1 << p))

    def __str__(self):
        return f'{self._value:0{self._size}b}'

    def bit_count(self):
        '''1になっているbitの個数を返す'''
        return self._value.bit_count()


def example():
    # 添字0は右端のbit。size=5なら添字0〜4を使える
    a = BitSet(5)
    a[1] = 1
    a[3] = 1
    print(a)              # 01010
    print(a[1])           # 1
    print(a.bit_count())  # 2
    a[1] = 0
    print(a)              # 01000

    b = BitSet(5)
    b[3] = 1
    b[4] = 1
    print(a & b)   # 01000: 共通部分
    print(a | b)   # 11000: 和集合
    print(a ^ b)   # 10000: 片方だけにあるbit
    print(a << 1)  # 10000: 新しいBitSetを返し、aは変わらない
    a <<= 2        # 自分自身を更新。範囲外のbitは捨てる
    print(a)       # 00000

    # 負の添字は末尾からの位置ではなく、独立した座標を表す
    positions = BitSet(3, negative_index=True)  # 添字-3〜2
    positions[-2] = 1
    positions[1] = 1
    print(positions[-2], positions[2])  # 1 0: 別の位置
    print(positions.bit_count())       # 2

    # 部分和DP: bit iが1なら合計iを作れる（固定長なので上限に注意）
    dp = BitSet(8)
    dp[0] = 1
    for x in [2, 3]:
        dp |= dp << x
    print([i for i in range(8) if dp[i]])  # [0, 2, 3, 5]
    print(dp.bit_count())                 # 4


if __name__ == '__main__':
    example()
