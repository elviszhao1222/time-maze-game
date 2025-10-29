#os库控制清屏
#time控制时间
#random负责BlackJack中魔鬼的抽牌
import os
import time
import random

#temp_choice储存每次用户的选择
#rpt_time是重复的次数
#cardPoints和cards先打表，o(1)的优秀算法哈哈
temp_choice = "n"
rpt_time = 0
cardPoints = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 10, 10, 10, 11]
cards = ["1", "2", "3", "4", "5", "6", "7", "8", "9", "10", "J", "Q", "K", "A"]

#文件读取类
class StoryFiles(object):
    def __init__(self,data):
        self.data=data

    #打开文件
    def readFile(self,filename):
        with open(filename,"r",encoding="utf-8") as f:
            self.data=f.readlines()
            print("file read sucess...\n")

    #打印某行
    def printStoryLine(self,line):
        print(StoryFiles.data[line-1])
        time.sleep(2)

    #打印连续行
    def printStoryLines(self,startLine,endLine):
        for i in range(startLine-1,endLine-1):
            print(StoryFiles.data[i])
            time.sleep(2)


#角色类
class Character(object):
    def __init__(self, hp, pos_R1, atk_R1):
        #角色数据
        self.hp_R1 = hp
        self.pos_R1 = pos_R1
        self.atk_R1 = atk_R1

    #攻击测试
    def fightTest(self,hpB,atkB):
        if (hpB+atkB>MainCharacter.atk_R1+MainCharacter.hp_R1):
            return 0
        else:
            return 1

    #BlackJack
    def blackJack(self):
        global temp_choice
        StoryFiles.readFile(StoryFiles,"BlackJack.txt")
        StoryFiles.printStoryLine(StoryFiles,1)
        temp_choice = input()
        StoryFiles.printStoryLine(StoryFiles,2)
        pool = input()

        #处理异常数据
        if (int(pool) < 10):
            StoryFiles.printStoryLine(StoryFiles,3)
            self.blackJack()
            return

        elif (MainCharacter.hp_R1 - int(pool) < 0):
            StoryFiles.printStoryLine(StoryFiles,4)
            return

        #抽牌
        if (temp_choice == "y"):

            #randint负责随机选取从0-13的牌
            aCard1 = random.randint(0, 13)
            bCard1 = random.randint(0, 13)
            bCard2 = random.randint(0, 13)
            bSum = cardPoints[bCard1] + cardPoints[bCard2]
            aSum = cardPoints[bCard1]
            aACount = 0
            bACount = 0

            #因为A既能做1又能做11所以需要一个特殊的判定
            if (aCard1 == 13):
                aACount += 1
            if (bCard1 == 13):
                bACount += 1
            if (bCard2 == 13):
                bACount += 1

            print(StoryFiles.data[4], cards[aCard1])
            time.sleep(2)
            print(StoryFiles.data[5], cards[bCard1], " ", cards[bCard2])
            time.sleep(2)

            while True:
                #21点
                if (bSum == 21):
                    StoryFiles.printStoryLine(StoryFiles,7)
                    MainCharacter.hp_R1 += int(pool) * 2
                    return
                
                StoryFiles.printStoryLine(StoryFiles,8)
                temp_choice=input()
                time.sleep(2)

                #继续摸牌
                if (temp_choice == "y"):
                    bNewCard = random.randint(0, 13)
                    print(StoryFiles.data[8], cards[bNewCard])
                    time.sleep(2)
                    if (bNewCard == 13):
                        bACount += 1
                    bSum += cardPoints[bNewCard]
                else:
                    break

                #超过21点
                if (bACount > 0 and bSum > 21):
                    bSum -= 10
                    bACount -= 1
                if (bSum > 21):
                    StoryFiles.printStoryLine(StoryFiles,10)
                    break

            while True:
                StoryFiles.printStoryLines(StoryFiles,11,12)
                print(aSum)
                time.sleep(2)

                #魔鬼小于17点继续摸
                if (aSum < 17):
                    aNewCard = random.randint(0, 13)
                    StoryFiles.printStoryLine(StoryFiles,13)
                    print(cards[aNewCard])

                    if (aNewCard == 13):
                        aACount += 1
                    aSum += cardPoints[aNewCard]

                else:
                    StoryFiles.printStoryLine(StoryFiles,14)
                    time.sleep(2)
                    if (aSum > bSum):
                        StoryFiles.printStoryLine(StoryFiles,15)
                        MainCharacter.hp_R1 -= int(pool)
                    if (aSum < bSum):
                        StoryFiles.printStoryLine(StoryFiles,16)
                        MainCharacter.hp_R1 += int(pool)
                    if (aSum == bSum):
                        StoryFiles.printStoryLine(StoryFiles,17)
                    return

                if (aACount > 0 and aSum > 21):
                    aSum -= 10
                    aACount -= 1
                if (aSum > 21):
                    StoryFiles.printStoryLine(StoryFiles,18)
                    time.sleep(2)
                    return

        if (temp_choice == "n"):
            StoryFiles.printStoryLine(StoryFiles,19)
            time.sleep(2)
            return

MainCharacter = Character(100, [0, 0], 1)

class MainStory(object):
    #初始章节
    def init_Cpt():
        #设定
        StoryFiles.readFile(StoryFiles,'init_Cpt.txt')
        StoryFiles.printStoryLines(StoryFiles,1,6)
        global temp_choice
        StoryFiles.printStoryLine(StoryFiles,7)
        temp_choice = input()

        if temp_choice == "n":
            os.system("pause")
        time.sleep(2)

    #第一章
    def Cpt_1(character):
        StoryFiles.readFile(StoryFiles,"Cpt_1.txt")

        #开头
        monsterA_hp = 110
        monsterA_atk = 30
        StoryFiles.printStoryLine(StoryFiles,1)
        time.sleep(1)

        #第一个小怪
        StoryFiles.printStoryLine(StoryFiles,2)
        yORn = input()

        if (yORn == "y"):
            StoryFiles.printStoryLine(StoryFiles,3)
        if yORn == "y" and MainCharacter.fightTest(monsterA_hp,monsterA_atk) == 0:
            return 1

        StoryFiles.printStoryLine(StoryFiles,4)
        MainCharacter.hp_R1 += 10
        MainCharacter.atk_R1 += 10
        MainCharacter.blackJack()


#主函数
def main():
    MainStory.init_Cpt()

    while (temp_choice == "y"):
        global rpt_time
        rpt_time += 1
        if MainStory.Cpt_1(MainCharacter):
            MainCharacter.hp_R1 += 20
            MainCharacter.atk_R1 += 20
            StoryFiles.readFile(StoryFiles,"death.txt")
            StoryFiles.printStoryLine(StoryFiles,1)
            print(MainCharacter.hp_R1)
            StoryFiles.printStoryLine(StoryFiles,2)
            print(MainCharacter.atk_R1)

            StoryFiles.printStoryLine(StoryFiles,3)
            time.sleep(3)
            StoryFiles.printStoryLine(StoryFiles,4)
            continue

        #结束
        StoryFiles.readFile(StoryFiles,"ENDS.txt")
        StoryFiles.printStoryLine(StoryFiles,1)
        break


main()