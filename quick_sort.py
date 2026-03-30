import random
import time

def main():
    random_data = random.choices(range(1, 11), k=10) # 乱数リスト作成。要素100個にしたい場合は(range(1, 101), k=100)とする。
    print('ソート前: ' + str(random_data))
    start = time.time()
    sorted_data = quick_sort(random_data, 0, len(random_data) - 1)
    end = time.time()
    print ('ソート後: ' + str(sorted_data))
    print(f"処理時間: {end - start:.6f} ")


def quick_sort(data, left, right): 
    i = left
    j = right 
    pivot = data[(left + right) // 2] #中央値を基準値に指定する。また、切り捨て除算のため、偶数の場合は左側が基準値になる。
    while i <= j: 
        while data[i] < pivot: 
            i += 1 
        while data[j] > pivot: 
            j -= 1 
        if i <= j: 
            data[i], data[j] = data[j], data[i] 
            i += 1 
            j -= 1 
   
    #　左担当の再帰
    if left < j: 
        quick_sort(data, left, j) 

    #　右担当の再帰
    if i < right: 
        quick_sort(data, i, right) 

    return data

if __name__ == "__main__":
    main()