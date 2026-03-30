import random
import time

def main():
    random_data = random.choices(range(1, 11), k=10) # 乱数リスト作成。要素100個にしたい場合は(range(1, 101), k=100)とする。
    print('ソート前: ' + str(random_data))
    start = time.time()
    sorted_data = bubble_sort(random_data)
    end = time.time()
    print('ソート後: ' + str(sorted_data))
    print(f"処理時間: {end - start:.6f} ")
    

def bubble_sort(arr):
    data = list(arr)
    n = len(data)
    for i in range(n):
        for j in range(n - i - 1):
           if data[j] > data[j + 1]:
               data[j], data[j + 1] = data[j + 1], data[j]

    return data
               

if __name__ == "__main__":
    main()