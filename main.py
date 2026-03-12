class HomeWork:

    def to_base(x, base):
        s = []

        while x > 0:
            s.append(x % base)
            x //= base

        return list(reversed(s))

    @staticmethod
    def task_1():
        for n in range(6, 1000):
            a = 7**500 - int('53', n)

            if a % 6 == 0:
                return n
                break

    @staticmethod
    def task_2():
        for p in range(1000, 10000):
            q = int(str(p)[::-1])

            if (4 * p**2 + 4 * p**1 + 1 * p**0) == (1 * q**2 + 4 * q**1 + 4 * q**0):
                return p
                break

    @staticmethod
    def task_3():
        lst = []
        alph = '0123456789ABC'

        for x in alph:
            a = int(f'537{x}623', 13) - int(f'6{x}35{x}2', 13)

            if a % 3 == 0:
                lst.append(a)

        return lst[-1]

    @staticmethod
    def task_4():
        res = set()
        alph = '0123456789ABCDEF'

        for y in range(9, 16):
            for x in range(y):
                a = int(f'5{x:x}{y:x}C', 16) + int(f'8{alph[x]}{alph[x]}7', y)

                res.add(a)

        return len(res)

    @staticmethod
    def task_5():
        pass

    @classmethod
    def task_6(cls):
        for n in range(1000):
            if (
                len(cls.to_base(n, 7)) == 2
                and len(cls.to_base(n, 6)) == 3
                and cls.to_base(n, 13)[-1] == 3
            ):
                return n

    @classmethod
    def task_7(cls):
        for i in range(2, 37):
            if len(cls.to_base(70, i)) == 3:
                return i

    @staticmethod
    def task_8():
        res = []
        alph = '0123456789ABCDEF'

        for x in alph:
            for y in alph:
                a = int(f'27A{x}23', 16) + int(f'8{y}E5D2', 16)

                if a % 5 == 0:
                    res.append(int(x, 16) + int(y, 16))

        return max(res)

    @staticmethod
    def task_9():
        alph = '0123456789ABCDEFGHIGKLMNOPQRSTUVWXYZ'

        for i in range(7, 37):
            for x in alph[:i]:
                for y in alph[:i]:
                    for z in alph[:i]:
                        a = int(f'{y}4{y}', i) + int(f'{y}65', i)

                        if a == int(f'{x}{z}33', i):
                            return int(f'{x}{y}{z}', i)

    @staticmethod
    def task_10():
        lst = []

        for x in range(111):
            a = x * 111 ** 3 + 3 * 111 ** 2 + 2 * 111 ** 1 + 1 * 111 ** 0
            b = 1 * 111 ** 4 + 7 * 111 ** 3 + x * 111 ** 2 + 4 * 111 ** 1 + 2 * 111 ** 0

            if (a + b) % 111 == 0:
                lst.append((a + b) // 111)

        return lst

    @staticmethod
    def task_11():
        res = []
        maxx = 0
        result = {}

        for x in range(57):
            for y in range(57):
                a = 5 * 57 ** 7 + 3 * 57 ** 6 + x * 57 ** 5 + 6 * 57 ** 4 + 6 * 57 ** 3 + \
                    y * 57 ** 2 + 3 * 57 ** 1 + 5 * 57 ** 0

                if a % 56 == 0:
                    b = y * 57 ** 1 + x * 57 ** 0

                    if b ** 0.5 == int(b ** 0.5):
                        
                        maxx = max(b, maxx)
                        if result.get(maxx):
                            ...
                        else:
                            result[maxx] = x * 57 ** 1 + y * 57 ** 0


        return result[maxx]

    @staticmethod
    def task_12():
        alph = '0123456789ABCDEFGHIGKLMNOPQRSTUVWXYZ'
        m = 1

        for x in alph[:12]:
            for y in alph[:18]:
                a = int(f'67{x}{x}3', 12) + int(f'2{x}9{x}', 14) + int(f'44{x}{x}3', 15) - int(f'2{x}{y}7', 18)

                if a == abs(a) and a % 77 == 0:
                    m *= int(x, 36)
                    m *= int(y, 36)

        return m

    @staticmethod
    def task_13():
        lst = []

        for x in range(98):

            a = 1 * 98 ** 4 + 2 * 98 ** 3 + x * 98 ** 2 + 4 * 98 ** 1 + 5 * 98 ** 0
            b = 1 * 123 ** 3 + x * 123 ** 2 + 9 * 123 ** 1 + 8 * 123 ** 0

            c = a + b

            if c % 123 == 0:
                lst.append(c // 123)

        return lst[-1]

    @classmethod
    def task_14(cls):
        a = 3 * 5 ** 1984 - 7 * 25 ** 777 - 11 * 125 * 125 ** 665 - 404

        a_5 = cls.to_base(abs(a), 5)
        
        return a_5.count(2)
            
            

print('1 задание: ', HomeWork.task_1())  # 8
print('2 задание: ', HomeWork.task_2())  # 3997
print('3 задание: ', HomeWork.task_3())  # 22949928
print('4 задание: ', HomeWork.task_4())  # 84
print('5 задание: ', HomeWork.task_5())  #
print('6 задание: ', HomeWork.task_6())  # 42
print('7 задание: ', HomeWork.task_7())  # 5
print('8 задание: ', HomeWork.task_8())  # 29
print('9 задание: ', HomeWork.task_9())  # 117
print('10 задание: ', HomeWork.task_10())  # что-то не так
print('11 задание: ', HomeWork.task_11())  # 3108
print('12 задание: ', HomeWork.task_12())  # 14688
print('13 задание: ', HomeWork.task_13())  # 792604
print('14 задание: ', HomeWork.task_14())  # 3
