#input="python is as good as like java"



class AniTest:

    language = "python"

    num = 0

    def __init__(anirban,lang):
        anirban.language = lang
        AniTest.num = AniTest.num +1



ani = AniTest("java")
ani1 = AniTest("ruby")

print(ani.language)

print(AniTest.language)
print(AniTest.__dict__)




print(ani.__dict__)

print(AniTest.num)



