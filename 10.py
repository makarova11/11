list1 = list(map(int, input().split()))
list2 = list(map(int, input().split()))
start, end = map(int, input().split())
start_idx = start - 1
end_idx = end - 1
part = list1[start_idx:end_idx + 1]
part_reversed = part[::-1]
new_list1 = list1[:start_idx] + list1[end_idx + 1:]
new_list2 = list2 + part_reversed

print(' '.join(map(str, new_list1)))
print(' '.join(map(str, new_list2)))