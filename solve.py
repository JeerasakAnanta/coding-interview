# code by Jeerasak Ananta SE
# Date 21/10/2025

# update 09/11/2025 : " I don’t think they need to hire me for this code, they need superior engineers"


# - all row must not contain the same character (in the same row and between rows)
# - In each row, from left to right must be sorted by Ascending
# - Any of row must not have the same character length
# - In the end, if there are character left that can be random to match the rules above then
#  output *remaining* = {list of remaining characters in the original order}

# condtion for this
# 1. Integer number that defines maximum of characters can be in each row and can be any number
# 2. characters (a to z)
#    char can be number
#    char can duplicated
#    chat sorted

# example for program
# Input 1: 5
# Input 2: 'edbca'


# ขัอตอนของการเเก้ solve!!!
# step 1: get input int max  for  alphabet  in to user_num   เขียนได้
# step 2: get input string from use in to user_str           เขียนได้
# step 3: sorting array user_str                             เขียนได้
# stpe 4: Remove duplicated                                  เขียนได้
# step 5: function การทำงานหลัก  generate_random_character     เขียนได้เเล้ว  ยังไม่ตรงความต้องการ

# methon remove  duplicated
from collections import OrderedDict

# random
import random

# string
import string


def coun_str_len(check_srt: str) -> int:
    """check len of string

    Args:
        check_srt (str): string from  user

    Returns:
        int: จำนวนของ ขนาดของความยาวของ string
    Example:
        : 'abcde' -> 5

    """
    result = 0
    for i in range(len(check_srt)):
        result += 1
    return result


def conver_string_to_lowecase(strings: str) -> str:
    """convrt string ให้เป็นตัวเล็ก
    1. ใช้งาน .lowercase
    2. retrun string lowercase เท่านั้น

    Args:
        strings (str): string input ไม่รู้ upser , lowercase

    Returns:
        str: lowercase string
    Example  "ABCde" -> "abcde"
    """
    return strings.lower()


def souring_array(array_string: str) -> str:
    """this function  sorting array from value array_string
    ไม่สามารถเขียน sort array ได้ขอใช้งาน เป็น String ให้เป็น Array(list) เเล้วใช้งาน.sort
    ของเขียนเป็น sudo code
    # 1. เปลี่ยนให้ ตัวของ string  ของ python ให้เป็น array เเล้ว เลียงตามลำดับของ ตัวอักษร  A  to Z จะ น้อย ไปมากอยู่เล้ว
    # 2 ให้เป็นเลียน list ให้เป็น String
    # 3. คืนค่าStringที่ได้ เรียงไปเเล้ว

    Args:
        array_string (str): array
    Returns:
        : string ที่เรียงเเล้ว
    Example :
         "edcba" ->"abcde"
    """
    # convrt string to list and use method .sorted
    sorted_char_list = sorted(array_string)
    # join string  after  sorted
    string_after_sort = "".join(sorted_char_list)
    # return string
    return string_after_sort


def remove_duplicated(strings: str) -> str:
    """ทำการลบ string  ที่ซ้ำกันออกจาก string

    Args:
        strings (str): string รับเข้ามา

    Returns:
        str: return string ลบตัวซ้ำออกไปเเล้ว
    example
        intput : "ABCDEEEE"
        retrun : "ABCDE"
    """
    remove_duplicated_strings = "".join(OrderedDict.fromkeys(strings))
    return remove_duplicated_strings


def generate_random_character(user_num: int, user_srt: str):
    """generat random charcatore function

    # 0. call function  conver_string_to_lowecase()  for conver string to lowecae
    # 1. call function  souring_array()  for sort string a to z
    # 2. call function  remove_duplicated() for  Remove duplicated
    # 3. ทำงาน logjic ของการทำงาน
    how it work
        start
            การทำงานจะเป็นการทำงาน loop while ทำงานกว่าจะเเสดง flag หมดเเล้วหรือ เหลือ
            1. call function  randome_string()
            2. call function  remember_string สำหรับการ update string ที่ใช้งาน เเล้ว
            3. เเสดงผลธ์ ของ string ออกมาก
            4.เเสดงผลของ *remaining* = ..... ของ String ที่เหลือ
        END
    Args:
        user_num (int): number of character
        user_srt (str): Array of string
    Example
        :Output 1:
            ace
            bd
    """
    # conver string to lowercas
    strings_low = conver_string_to_lowecase(user_srt)

    # sorting  string
    strings_sorted = souring_array(strings_low)

    # remove  remove duplicated string
    strings = remove_duplicated(strings_sorted)

    remember = []

    for i in range(user_num):
        result_str = "".join(
            (random.choice(strings) for i in range(random.randint(1, user_num)))
        )
        result_str = remove_duplicated(result_str)
        result_str = souring_array(result_str)
        if result_str not in remember:
            remember.append(result_str)

    #
    temp_show = remove_duplicated(souring_array(conver_string_to_lowecase(user_srt)))
    tem = temp_show

    # show item in list
    for i in range(len(remember)):
        print("Output", i + 1, ":")
        print("\t", remember[i])
        print("\t", tem.replace(remember[i], ""))
        print()
        tem = temp_show


def main():

    # Input ตัวเลขจะตั้งเป็นเลขเท่าน้้น
    user_int = int(input("Input 1:"))

    # Input ตัว String จะต้องเป็น String เท่านั้น
    user_str = str(input("Input 2:"))

    # call function
    generate_random_character(user_int, user_str)


# start
main()
