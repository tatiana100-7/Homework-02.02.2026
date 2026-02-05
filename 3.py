n = int(input())
for _ in range(n):
    cubes = list(map(int, input().split()))
    pyramid = []
    left = 0
    right = len(cubes) - 1
    possible = True
    while left <= right:
        if not pyramid:
            if cubes[left] >= cubes[right]:
                pyramid.append(cubes[left])
                left += 1
            else:
                pyramid.append(cubes[right])
                right -= 1
        else:
            can_take_left = (cubes[left] <= pyramid[-1]) and (left <= right)
            can_take_right = (cubes[right] <= pyramid[-1]) and (left <= right)
            if not can_take_left and not can_take_right:
                possible = False
                break
            elif can_take_left and not can_take_right:
                pyramid.append(cubes[left])
                left += 1
            elif not can_take_left and can_take_right:
                pyramid.append(cubes[right])
                right -= 1
            else:
                if cubes[left] >= cubes[right]:
                    pyramid.append(cubes[left])
                    left += 1
                else:
                    pyramid.append(cubes[right])
                    right -= 1
    if possible:
        print(' '.join(map(str, pyramid)))
    else:
        print('НЕТ')