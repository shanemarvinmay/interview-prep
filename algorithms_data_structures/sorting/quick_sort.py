def quick_sort(ar, l, r):
    if l >= r:
        return
    pivot_idx = partition(ar, l, r)
    quick_sort(ar, l, pivot_idx-1)
    quick_sort(ar, pivot_idx+1, r)

def partition(ar, l, r):
    pivot_val = ar[r]
    boundary = l

    for cur in range(l, r):
        if ar[cur] < pivot_val:
            ar[cur], ar[boundary] = ar[boundary], ar[cur]
            boundary += 1

    ar[boundary], ar[r] = ar[r], ar[boundary]
    return boundary