import time 
import random
import pygame
 
pygame.mixer.init()


rocks = 0 #currency
hp_shard = 0 #Hp upgrades

 #colour test

RED = '\033[31m'
GREEN = '\033[32m'
YELLOW = '\033[33m'
PURPLE = '\033[95m'
CREAM = '\033[93m'
LIGHT_BLUE = '\033[94m'
MINT = '\033[92m'
TEST = '\033[90m'
RESET = '\033[0m'

shop_beg = False
wood_alive = True #so you cant replay boss

stone = False
iron = False
gold = False
diamond = False
golmite = False
admite = False







p_position = "home"
                

game = True
print (" \n \n \n ")

#So i can go to previous areas/always check if something is true

while game == True:
    


    if p_position == "home":
        pygame.mixer.music.stop()       
        pygame.mixer.music.load("old game/crossroad.mp3")
        pygame.mixer.music.play()
        
        print (f"{CREAM}Once upon a time, there was a lusious forest with huge a huge kingdom and that kingdom created their own guardian beast, a giant tree golem, the land was then very prosperous and peaceful.")
        time.sleep (6)
        print ("But then one day, a world war occured and the divine phenoix nation attacked")
        time.sleep (3)
        print ("After the war, the nation was in ruins, any few survivors left for another kingdom to join, and the ancient golem was forgoten.")
        time.sleep (4)
        print ("Eventually nature reclaimed the kingdom, and it is now known as the Green ruins.")
        time.sleep (6)
        print (f"But one day something has been killing adventures that go to the forest outside of the Ruins and your here to save the day!{RESET}")
        time.sleep (4)



        print ("But First You Must Choose Your Class!")
        time.sleep (3)
        


#So plauer can choose fight style they want to choose.
        wepon_choice = False

        while wepon_choice == False:
            fight_style = str(input("Choose your class Sword, Hammer, Spell Caster: "))
    

            if fight_style == "Sword":
                wepon = "Sword"
                wepon_choice = True
            elif fight_style == "Hammer":
                wepon = "Hammer"
                wepon_choice = True
            elif fight_style == "Spell Caster":
                wepon = "Spell_book"
                wepon_choice = True

            else:
                print ("Error, type ur class exactly as shown")
                wepon_choice = False
    
        if wepon_choice == True:
            print ("Now it's time for you to explore, time to go to the crossroads!")
            p_position = "crossroad"
        


#choose your path

    if p_position == "crossroad":
        pygame.mixer.music.stop()
                
        pygame.mixer.music.load("old game/crossroad.mp3")
        pygame.mixer.music.play()

        print("           _____ ")
        print("          ⬛️   ⬛️")
        print("         ⬛️     ⬛️   (To shop)")
        print("        ⬛️       ⬛️")
        print("        ⬛️_______⬛️")
        print("   Tunnel ⤴ / ")
        print("            /")
        print("           /")
        print("          /             🟩🟩")
        print("         /            🟩🟩🟩🟩")
        print("        /            🟩🟩🟫🟩🟩")
        print("       /                 🟫 ")
        print(" 🗿   /                  🟫 ")
        print("_____/___________________________")
        print(" Home            Forest →")



        path_one = False
    
        while path_one == False:
            path_1 = str(input("choose your direction: "))
    

            if path_1 == "Tunnel":
                choice_1 = "shop"
                path_one = True
            
            elif path_1 == "Forest":
                choice_1 = "forest"
                path_one = True
            else:
                print("error type again")
                path_one = False
    
        if path_one == True:
            print (F"{GREEN}Time to go ahead!{RESET}")
            p_position = choice_1
        

    



#upgrade wepon

    if p_position == "shop":

        pygame.mixer.music.stop()
                
        pygame.mixer.music.load("old game/shop.mp3")
        pygame.mixer.music.play()

        print (f"{YELLOW}hello, welcome to my shop new travler, what are you buying today? \n I have a wooden, stone, iron, gold, and diamond {wepon}s,{RESET} ")



        shop_item = input("Type A2 for stone\n type A3 for iron\n type A4 for gold\n type A5 for diamond \n or type A1 to ask for rocks : ")
        if shop_item == "A1":
            beg = input("Type one to ask for money \n Type anything else to leave:  ")

            price = 0

            
            shop_beg = True

#annoy shopkeeper = death
            for i in range(5):
                if shop_beg == True:
                    if beg == "one":
                        print(f"{CREAM}NO, GET OUTTA HERE BROKIE!{RESET}")
                        beg = input("Type one to ask for money \n Type anything else to leave:  ")
                    else:
                        shop_beg = False


            if beg == "one":
                print(f"{RED}The shopkeeper gets irritated and charges up an attack\n Before you could dodge, you got hit and killed.{RESET}")
                game = False
            else:
                p_position = "crossroad"

            
    
        elif shop_item == "A2":
    
    
            print("Costs 30 rocks")
            print("Proccesing payment")
            price = 30

        elif shop_item == "A3":
    
    
            print("Costs 60 rocks") 
            print("Proccesing payment")
            price = 60

        elif shop_item == "A4":
    
    
            print("Costs 150 rocks") 
            print("Proccesing payment")
            price = 150


        elif shop_item == "A5":
    
    
            print("Costs 250 rocks") 
            print("Proccesing payment")
            price = 250


        elif shop_item == "MOAI": #Easter egg/secret
    
    
            moai_count = int(input(f"{LIGHT_BLUE}How many MOAI did you find?: "))
            if moai_count == 7:
                admite = True
                print (f"{GREEN}correct{RESET}")
            else:
                admite = False
                print (f"{RED}Wrong{RESET}")
            print("Proccesing payment")
            price = 0
    
        else:
            print("invald Number")
            cash = 0
            price = 0


        if rocks == price:
            print("Your change is $0")
            rocks = 0
        elif rocks < price:
            print("insufficient funds")
        elif rocks > price:
            change = rocks - price
            rocks = rocks - price

            print(f"Your change is ${change:.0f}")
        else:
            print("       ")
        time.sleep (3)
        if shop_beg == False:
            print (f"{GREEN}Now you leave the tunnel shop.{RESET}")
            p_position = "crossroad"








    if wepon == "Hammer":
        dmg1 = 15
        dmg2 = 25

    if wepon == "Sword":
        dmg1 = 16
        dmg2 = 19

    if wepon == "Spell_book":
        dmg1 = 17
        dmg2 = 18

   

    if admite  == True:   #secret upgrade
        p_dmg1 = dmg1 * 5
        p_dmg2 = dmg2 * 5

    else:
        if golmite == True:    #get when beat guardian
            p_dmg1 = dmg1 * 3.8
            p_dmg2 = dmg2 * 3.8

        else:
            if diamond == True:  #max shop item upgrade
                p_dmg1 = dmg1 * 3
                p_dmg2 = dmg2 * 3

            else:
                if gold == True:
                    p_dmg1 = dmg1 * 2.6
                    p_dmg2 = dmg2 * 2.6

                else:
                    if iron == True:
                        p_dmg1 = dmg1 * 1.9
                        p_dmg2 = dmg2 * 1.9

                    else:
                        if stone == True:
                            p_dmg1 = dmg1 * 1.4
                            p_dmg2 = dmg2 * 1.4

                        else:            
                            p_dmg1 = dmg1
                            p_dmg2 = dmg2

                    





    if p_position == "forest":

        pygame.mixer.music.stop()
                
        pygame.mixer.music.load("old game/forest.mp3")
        pygame.mixer.music.play()
        print("                    🟩🟩               🗿         🟩")
        print("                  🟩🟩🟩🟩                       🟩🟩                🟩🟩")
        print("                 🟩🟩🟫🟩🟩                                        🟩🟩🟩🟩                   _________")
        print("                     🟫                 🟩                        🟩🟩🟫🟩🟩                  |  RUN   |")
        print("                     🟫                                               🟫        🟩            | BEWARE!|")
        print("                                 🟩                                   🟫       🟩🟩           |________|")
        print("  🟩                            🟩🟩                                                              |")
        print("                                                                                                   |")
        print("______________________________________________________________________________________/-_-_-_-_-_-_-_-_-_-_")
        print("_______________________________________________________________________________________/")
        print("")
        print("                            🟩🟩")
        print("                          🟩🟩🟩🟩                             🟩                   🟩")
        print("                         🟩🟩🟫🟩🟩                           🟩🟩                 🟩🟩")
        print("                             🟫                                                    🟩🟩🟩")
        print("    🟩🟩                     🟫                🟩")
        print("   🟩🟩🟩                                     🟩🟩")
        print("")
        print (" ⬅ Back       Ahead →")


        time.sleep (4)

        #So your able to choose your path.
        path_two = False
    
        while path_two == False:
            path_2 = str(input("choose your direction: "))
    

            if path_2 == "Back":
                choice_2 = "crossroad"
                path_two = True
            
            elif path_2 == "Ahead":
                choice_2 = "deep_forest"
                path_two = True
            else:
                print("error type again")
                path_two = False
    
        if path_two == True:
            print (F"{GREEN}Time to go ahead!{RESET}")
            p_position = choice_2








    if p_position == "deep_forest":
        pygame.mixer.music.stop()
        
        pygame.mixer.music.load("old game/deep_forest.mp3")
        pygame.mixer.music.play()
        

        print("")
        print("              🟩🟩")
        print("            🟩🟩🟩🟩")
        print("           🟩🟩🟫🟩🟩                                                  🟩🟩")
        print("         🟩🟩🟩🟫🟩🟩🟩              🟩                              🟩🟩🟩🟩")
        print("              🟫🟫                  🟩🟩                            🟩🟩🟫🟩🟩")
        print("              🟫🟫                 🟩🟩🟩                         🟩🟩🟩🟫🟩🟩🟩           🟫  (Tree golem)")
        print("              🟫🟫                🟩🟩🟩🟩                             🟫🟫              🟩🟫🟩")
        print("              🟫🟫                                                     🟫🟫             🟩🟫🟫🟩")
        print("                                                                       🟫🟫                🟫")
        print("")
        print("")
        print("_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-")
        print("_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-")
        print("       ")
        print("")
        print("                        🟩🟩")
        print("                      🟩🟩🟩🟩")
        print("                     🟩🟩🟫🟩🟩                               🟩🟩")
        print("                   🟩🟩🟩🟫🟩🟩🟩                           🟩🟩🟩🟩")
        print("                        🟫🟫                               🟩🟩🟫🟩🟩")
        print("                        🟫🟫                             🟩🟩🟩🟫🟩🟩🟩")
        print("                        🟫🟫                                  🟫🟫       O RUN AWAY!!  ")
        print("                        🟫🟫                                  🟫🟫      -|- (Injured guy)                                        🗿")
        print("                                                              🟫🟫       )(")
        print("                                                              🟫🟫")
        print("")
        print("   ⬅ Back  or  Ahead ➡️   ")







        time.sleep (4)
    
        path_three = False
    
        while path_three == False:
            path_3 = str(input("choose your direction: "))
    

            if path_3 == "Back":
                choice_3 = "forest"
                path_three = True
                print (F"{GREEN}Time to go back!{RESET}")
            
            elif path_3 == "Ahead":
                choice_3 = "golem"
                path_three = True
                print (F"{GREEN}Time to go ahead!  \n  Ahhhhh watch out! Its a Golemite!!{RESET}")
            
            else:
                print("error type again")
                path_three = False
    
        if path_three == True:
        
            p_position = choice_3











#fight to earn money

    if p_position == "golem":
        pygame.mixer.music.stop()
                
        pygame.mixer.music.load("old game/battle_1.mp3")
        pygame.mixer.music.play()

        p_hp = 100
        e_hp = 70
        p_atk = 0
        e_atk = 0

        flag = False

        print("A golemite has appeared!\n")

        while flag == False:
    
            strat = int(input("Fight 1 or Heal 2 (dont just hit enter or you must restart):  "))
            if strat == 1:
                p_atk = random.randint(p_dmg1,p_dmg2)
                e_atk = random.randint(9,37)
                print  (f"{GREEN}Player attacks for {p_atk} {RESET}\n {RED} Enemy attacks for {e_atk} {RESET}")
                p_hp -= e_atk
                e_hp -= p_atk
                print(f"{GREEN} Player has {p_hp:.0f} left. \n {RED}Enemy has {e_hp:.0f} left. {RESET}")


            elif strat == 2:
                p_d = random.uniform(1.2,1.2)
                e_d = random.uniform(1.1,1.3)
        
                print  (f"{GREEN}Player attacks for 0 {RESET}\n {RED} Enemy attacks for 0 {RESET}")
                p_hp = p_hp * p_d
                e_hp = e_hp * e_d

                if p_hp > 120 + hp_shard:
                    p_hp = 120 + hp_shard

                    if e_hp > 100:
                        e_hp = 100
        
                print(f"{GREEN} Player has {p_hp:.0f} left. \n {RED}Enemy has {e_hp:.0f} left. {RESET}")

            #secret admin ability
            elif strat == 67:
                e_hp = 1
                p_hp = 100
                print ("Secret event has occured")
        
        

            else: print ("error, type again ")
    

        
    
            if p_hp <= 0 and e_hp > 0:
                flag = True
                print("Game over, you LOSE.\n Restart the game.")
            elif e_hp <= 0 and p_hp > 0:
                flag = True
                print("Game over, you WIN! \n You earned 50 rocks! \n Time to continue your adventure.")
                p_position = "deep_forest_2"
                rocks = rocks + 50
            elif e_hp <= 0 and p_hp <= 0:
                flag = True
                print("Game over, double knock out.\n Restart the game.")
            else:
                flag = False










    if p_position == "deep_forest_2":
        pygame.mixer.music.stop()
                
        pygame.mixer.music.load("old game/deep_forest.mp3")
        pygame.mixer.music.play()

        print("       🟩🟩🟩                                             🗿  ")
        print("     🟩🟩🟩🟩🟩")
        print("    🟩🟩🟫🟫🟩🟩        🟩")
        print("        🟫🟫           🟩🟩               🟩🟩")
        print("        🟫🟫                            🟩🟩🟩🟩")
        print("        🟫🟫           Ahead➡️         🟩🟩🟫🟩🟩    ")
        print("-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-     🟫🟫")
        print("    ⬅️. Back                         /     🟫🟫            ")           
        print("                                 /        🟫🟫                ")               
        print("              Follow             /                          ")                                                   
        print("                ⬇️             /")
        print("             (Golmite)         /")
        print("                             /")
        print("                             /")
        print("                           /")
        print("                           /")

        time.sleep (4)
    
        path_four = False
    
        while path_four == False:
            path_4 = str(input("choose your direction: "))
    

            if path_4 == "Back":
                choice_4 = "forest"
                path_four = True
                print (F"{GREEN}Time to go back!{RESET}")
            
            elif path_4 == "Ahead":
                if wood_alive == True:
                    choice_4 = "ruins"
                else: choice_4 = "ruins_2"
                path_four = True
                print (F"{GREEN}Time to go ahead! {RESET}")

            elif path_4 == "Follow":
                choice_4 = "oasis"
                path_four = True
                print (F"{GREEN}Lets follow the golem!!{RESET}")
            
            
            else:
                print("error type again")
                path_four = False
    
        if path_four == True:
            print (F"{GREEN}Time to go ahead!{RESET}")
            p_position = choice_4
        

#kinda like mini boss if you decide to fight


    if p_position == "oasis":

        pygame.mixer.music.stop()
                
        pygame.mixer.music.load("old game/oasis.mp3")
        pygame.mixer.music.play()
                     
        print("              Back ⬆️")
        print("                     /")
        print("                    /       🟩🟩🟩")
        print("   Fight           /       🟩🟫🟩🟩")
        print("      ⬇️            /       🟩 🟫              🗿")
        print("     🟩          /           🟫")
        print("      🟩                            🟩🟩")
        print("        🟩                         🟩🟫🟩         ")         
        print("        🟩                           🟫       🟩")
        print("         🟩                                   🟩")
        print("           🟩               (Golems)          🟩")
        print("           🟩          🟩         🟩         🟩")
        print("            🟩       🟩🟫🟩     🟩🟫🟦     🟩")
        print("              🟩      🟫🟫       🟫🟫     🟩")
        print("                🟩                       🟩")
        print("                  🟩         🟩🟩🟩🟩🟩🟩")
        print("                   🟩🟩🟩🟦🟦🟦🟦🟦🟩🟩")
        print("                      🟨🟦🟦🟦🟦🟦🟦🟩  (Pond) ")      
        print("                       🟨🟦🟦🟦🟦🟦🟩")
        print("                        🟨🟨🟨🟨🟨🟩")
                                           

        path_seven = False
    
        while path_seven == False:
            path_7 = str(input("choose your direction: "))
    

            if path_7 == "Back":
                choice_7 = "deep_forest_2"
                path_seven = True
                print (F"{GREEN}Time to go back!{RESET}")
            
            if path_7 == "Fight":
                choice_7 = "golem_2"
                path_seven = True
                print (F"{GREEN}Time to go Ahead!{RESET}")

            
            
            else:
                print("error type again")
                path_five = False
    
        if path_seven == True:
        
            p_position = choice_7


    
#first health upgrade

    if p_position == "golem_2":
        pygame.mixer.music.stop()
                
        pygame.mixer.music.load("old game/battle_1.mp3")
        pygame.mixer.music.play()


        flag = False

        print (f"{YELLOW}You find two tree golems, but you notice they seem scared...\n But Suddenly they attack you!")   
        time.sleep(4)
        print (f"{RED} Rahh!")
        time.sleep(1)    
        print(f"{YELLOW} You notice that this oasis is outside of the deep woods but why would a tree golem come here?  {RESET} \n")
        time.sleep(4)

        #make golems alive so if one dies damage is halfed
        golem_1 = True
        golem_2 = True
        p_hp = 110
        e_hp_1 = 80
        e_hp_2 = 65
        p_atk = 0
        e_atk = 0


        while flag == False:
        #fight system because golem wanna fight
            if e_hp_1 <= 0:
                golem_1 = False
            if e_hp_2 <= 0:
                golem_2 = False
            
            strat = int(input("Fight 1 or Heal 2 (dont just hit enter or you must restart):  "))
            if strat == 1:
                strat_2 = int(input("Fight Right golem (1) or Left golem (2):  "))
                p_atk = random.uniform(p_dmg1,p_dmg2)
                e_atk = random.randint(6,22)

                if strat_2 == 1:
                    enemy = "Right"
                    e_hp_1 -= p_atk
                elif strat_2 == 2:
                    enemy = "Left"                
                    e_hp_2 -= p_atk            

                if golem_1 == True and golem_2 == True:
                    print  (f"{GREEN}Player attacks {enemy} Golemite for {p_atk:.0f} {RESET}\n {RED} Golemites attacks for {e_atk} each {RESET}")

                else:
                    print  (f"{GREEN}Player attacks {enemy} Golemite for {p_atk:.0f} {RESET}\n {RED} remaining Golemite attacks for {e_atk} {RESET}")                
                
                if golem_1 == True:
                    p_hp -= e_atk 
                if golem_2 == True:
                    p_hp -= e_atk 
            
                print(f"{GREEN} Player has {p_hp:.0f} left. \n {RED}Right Enemy has {e_hp_1:.0f} left. \n Left Enemy has {e_hp_2:.0f} left. {RESET}")


            elif strat == 2:
                p_d = random.uniform(1.17,1.22)
            
                e_d = random.uniform(1.11,1.31)
        
                print  (f"{GREEN}Player attacks for 0 {RESET}\n {RED} Enemy attacks for 0 {RESET}")
                p_hp = (p_hp * p_d) + 5
                if golem_1 == True:
                    e_hp_1 = e_hp_1 * e_d
                if golem_2 == True:   
                    e_hp_2 = e_hp_2 * e_d
            
                if p_hp > 120 + hp_shard:
                    p_hp = 120 + hp_shard

                if e_hp_1 > 110:
                    e_hp_1 = 110
                
                if e_hp_2 >105:
                    e_hp_2 = 105
            
                print(f"{GREEN} Player has {p_hp:.0f} left. \n {RED}Right Enemy has {e_hp_1:.0f} left \n Left Enemy has {e_hp_2:.0f} {RESET}")

            #secret admin ability shh (might keep after test cuz funni)
            elif strat == 67:
                e_hp_1 = 10
                p_hp = 100
                print ("Secret event has occured")
        
        

            else: strat = int(input("Fight 1 or Heal 2:  "))
    

    
    

            #endings
    
            if p_hp <= 0 and e_hp_1 > 0 or p_hp <= 0 and e_hp_2 >0:
                flag = True
                print("Game over, you LOSE.\n Restart the game.")
                game = False
            
            elif e_hp_1 <= 0 and e_hp_2 <= 0 and p_hp > 0:
                flag = True
                print (f"{RED} ARGHHHhh...{RESET}")
                print (f"{MINT} Found a weak health shard!{RESET}")
                print("You WIN! \n You earned 100 rocks! \n Time to continue your adventure.")
                rocks = rocks + 100
                if hp_shard <30:
                    hp_shard = 30
                p_position = "deep_forest_2"
            elif  e_hp_1 <= 0 and e_hp_2 <= 0 and p_hp <= 0:
                flag = True
                print (f"{RED} Arghh...{RESET}")
                print("Game over, double knock out.\n Restart the game.")
                game = False
            else:
                flag = False


    
    if p_position == "ruins":
        pygame.mixer.music.stop()
                
        pygame.mixer.music.load("old game/ruins.mp3")
        pygame.mixer.music.play()
        print (f"···································································")
        print (f":  ________         _____                     ___       _         :")
        print (f": /_  __/ /  ___   / ___/______ ___ ___      / _ \__ __(_)__  ___ :")
        print (f":  / / / _ \/ -_) / (_ / __/ -_) -_) _ \    / , _/ // / / _ \(_-< :")
        print (f": /_/ /_//_/\__/  \___/_/  \__/\__/_//_/   /_/|_|\_,_/_/_//_/___/ :")
        print (f"···································································")
    
        time.sleep (3)
        print ("\n \n")

        print("                                      █                      █                                  🗿")
        print("              🟩🟩                    ██▄▇▄█▋           █    █                                        ")
        print("            🟩🟩🟩🟩                                     █▄▇█▋                                                       ")
        print("           🟩🟩🟫🟩🟩                                                 🟩🟩")
        print("         🟩🟩🟩🟫🟩🟩🟩                                            🟩🟩🟩🟩                            ")
        print("              🟫🟫                  🟩🟩                           🟩🟩🟫🟩🟩                    █   ▄                          ")
        print("              🟫🟫                 🟩🟩🟩                        🟩🟩🟩🟫🟩🟩🟩                  █   ▐                    ")
        print("              🟫🟫                🟩🟩🟩                               🟫🟫                      ▐▇▄▄█▋                 ")
        print("              🟫🟫                                       ▊    ▊        🟫🟫                                   ")                                      
        print("                          █     █                         ▊____▊        🟫🟫                                🟩   🟩🟩   🟩                         ")
        print("                          ██▄▇▄█▋                                                                             🟩🟩🟫🟩🟩               ")
        print("                                                                                                           🟩 🟩🟨🟫🟨🟩 🟩               ")
        print("_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-|                  🟩 🟩🟫🟫🟫🟩 🟩           ")
        print("_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-|                    🟩🟫🟫🟫🟫🟩           ")    
        print("                                                                _                                           🟩 🟫____🟫 🟩                                                                                                ")
        print("                                                               |    |                                           🟫🟫🟫                                                          ")
        print("                        🟩🟩                             ███▄▉____▐▇▄                                            🟫🟫                          ")
        print("                      🟩🟩🟩🟩                                                                                 🟫🟫🟫              ")
        print("                     🟩🟩🟫🟩🟩                               🟩🟩                                     🟩🟨🟫🟫🟫🟫🟫🟫🟨🟩                            ")
        print("                   🟩🟩🟩🟫🟩🟩🟩                          🟩🟩🟩🟩                                  🟩🟩🟨🟫🟫🟫🟫🟫🟨🟩🟩🟩                                                        🗿   ")
        print("                        🟫🟫             ▉ ▉               🟩🟩🟫🟩🟩                               🟩🟩    🟫🟫🟫🟫🟫      🟩🟩                              ")
        print("                        🟫🟫           ▐     ▐▇▄         🟩🟩🟩🟫🟩🟩🟩        █                   🟩🟩      🟫🟫🟫🟫       🟩🟩           ")
        print("                        🟫🟫           ▉      ▐▇▄              🟫🟫             █    █             | | |      🟫🟫🟨🟫       | | |      ")
        print("                        🟫🟫          ▉        ▐▇▄             🟫🟫             ██▄▇▄█▋                       🟫🟨🟫🟫              ")
        print("                                        ▉____ ____▉            🟫🟫                                            🟨🟫🟫🟨                           ")
        print("         ▕▃▇█▄    ▄▇▄█                                         🟫🟫                                           🟫🟨  🟫🟫                         ")
        print("                                                     ██▄▇▄█▋                                                  🟨🟫   🟫🟫                          ")
        print("                                                     █     █                                                  🟩🟫    🟩🟫                       ")
        print("                                                     █                                 🗿                     🟩🟩    🟩🟩                                  ")
        print("                                                                                                              🟩🟩>   🟩🟩>                        ")
        print("                 ⬅️  Back          Ahead➡️")

        time.sleep (4)

        path_five = False
    
        while path_five == False:
            path_5 = str(input("choose your direction: "))
    

            if path_5 == "Back":
                choice_5 = "deep_forest_2"
                path_five = True
                print (F"{GREEN}Time to go back!{RESET}")
            
            elif path_5 == "Ahead":
                choice_5 = "elder_wood"
                path_five = True
                print (F"{GREEN}Time to go ahead! {RESET}")


            
            
            else:
                print("error type again")
                path_five = False
    
        if path_five == True:
        
            p_position = choice_5




            



 #Boss fight

    if p_position == "elder_wood":
        pygame.mixer.music.stop()
                
        pygame.mixer.music.load("old game/boss.mp3")
        pygame.mixer.music.play()
    
        p_hp = 120
        e_hp = 450
        p_atk = 0
        e_atk = 0

        flag = False

        print (f"{YELLOW}Suddenly, the ground trembles and the large tree stands up!")                                                                                                                                                                                                                                                                                                                                                                                                                              

        time.sleep (3)
        print (f"{GREEN}It's The Watcher Of The Moss Lands...")
        time.sleep (2)
    
        print (f"{GREEN}·······················································\n:  ________  _____     ______   ________  _______     :\n: |_   __  ||_   _|   |_   _ `.|_   __  ||_   __ \    :\n:   | |_ \_|  | |       | | `. \ | |_ \_|  | |__) |   :\n:   |  _| _   | |   _   | |  | | |  _| _   |  __ /    :\n:  _| |__/ | _| |__/ | _| |_.' /_| |__/ | _| |  \ \_  :\n: |________||________||______.'|________||____| |___| :")
        print (f":     ____      ____   ___      ___   ______          :\n:    |_  _|    |_  _|.'   `.  .'   `.|_   _ `.        :\n:      \ \  /\  / / /  .-.  \/  .-.  \ | | `. \       :\n:       \ \/  \/ /  | |   | || |   | | | |  | |       :\n:        \  /\  /   \  `-'  /\  `-'  /_| |_.' /       :\n:         \/  \/     `.___.'  `.___.'|______.'        :\n·······················································")

        time.sleep (3)

        print (f"{RED} RAHHHHHGH!!")


        time.sleep (2)
        print(f"{YELLOW} Your body trembles infront of the great guardian.\n But something feels off... {RESET} \n")

        while flag == False:

            #fight system because golem wanna fight
    
            strat = int(input("Fight 1 or Heal 2 (dont just hit enter or you must restart):  "))
            if strat == 1:
                p_atk = random.uniform(p_dmg1,p_dmg2)
                e_atk = random.randint(23,40)
                print  (f"{GREEN}Player attacks for {p_atk:.0f} {RESET}\n {RED} Enemy attacks for {e_atk} {RESET}")
                p_hp -= e_atk
                e_hp -= p_atk
                print(f"{GREEN} Player has {p_hp:.0f} left. \n {RED}Enemy has {e_hp:.0f} left. {RESET}")


            elif strat == 2:
                p_d = random.uniform(1.17,1.22)
            
                e_d = random.uniform(1.01,1.11)
        
                print  (f"{GREEN}Player attacks for 0 {RESET}\n {RED} Enemy attacks for 0 {RESET}")
                p_hp = (p_hp * p_d) + 5
                e_hp = e_hp * e_d

                if p_hp > 120 + hp_shard:
                    p_hp = 120 + hp_shard

                if e_hp > 500:
                    e_hp = 500
        
                print(f"{GREEN} Player has {p_hp:.0f} left. \n {RED}Enemy has {e_hp:.0f} left. {RESET}")

            #secret admin ability shh (might keep after test cuz funni)
            elif strat == 69:
                e_hp = 10
                p_hp = 100
                print ("Secret event has occured")
        
        

            else: print ("Error type 1 or 2  ")
    

    
    

            #endings/lore
    
            if p_hp <= 0 and e_hp > 0:
                flag = True
                print("Game over, you LOSE.\n Restart the game.")

                print (f"{PURPLE} Heheh, good job old Wood, you finally have a use...{RESET}")
            
            elif e_hp <= 0 and p_hp > 0:
                flag = True
                print (f"{RED} ARGHHHhh...{RESET}")
                print (f"{MINT}You found an hp shard!{RESET}")
                print("Game over, you WIN! \n You earned 1000 rocks! \n Time to continue your adventure.")
                p_position = "end"
                rocks = rocks + 1000
                golmite = True #wepon upgrade.
                hp_shard = 80
            elif e_hp <= 0 and p_hp <= 0:
                flag = True
                print (f"{RED} ARGHHHhh...{RESET}")
                print("Game over, double knock out.\n Restart the game.")
                print (f"{PURPLE}That was unexpected, and a bit annoying \n Oh well, I got what I needed. Time to leave. {RESET}")
                hp_shard = 80
            else:
                flag = False

    

    if p_position == "end":
        wood_alive = False

     #lore is good
        print (f" {YELLOW} After Elder Wood the Watcher was defeated, you notice something on its foot. \n It looks like a purple glass shard stuck in its foot and it seems to be slowly spreading through his body in a vein pattern…")
        time.sleep (6)
        print ("THEN, you notice someone running away and was wearing black and purple, but you didn’t see their face.")
        time.sleep (4)
        print (f"Suddenly a thought comes across your mind, why would Elder Wood ever attack people in the small forest? \n Unless, he was never in control!{RESET}")
        time.sleep (4)
        print ("This is the end for now, a future update may occur! :) ")
        time.sleep (4)

        p_position = "ruins_2"








    if p_position == "ruins_2":
        pygame.mixer.music.stop()
                
        pygame.mixer.music.load("old game/ruins.mp3")
        pygame.mixer.music.play()

        print (f"···································································")
        print (f":  ________         _____                     ___       _         :")
        print (f": /_  __/ /  ___   / ___/______ ___ ___      / _ \__ __(_)__  ___ :")
        print (f":  / / / _ \/ -_) / (_ / __/ -_) -_) _ \    / , _/ // / / _ \(_-< :")
        print (f": /_/ /_//_/\__/  \___/_/  \__/\__/_//_/   /_/|_|\_,_/_/_//_/___/ :")
        print (f"···································································")
    
        time.sleep (2)
        print ("\n \n")

        print("                                      █                      █                                  🗿")
        print("              🟩🟩                    ██▄▇▄█▋           █    █                                        ")
        print("            🟩🟩🟩🟩                                     █▄▇█▋                                                       ")
        print("           🟩🟩🟫🟩🟩                                                 🟩🟩")
        print("         🟩🟩🟩🟫🟩🟩🟩                                            🟩🟩🟩🟩                            ")
        print("              🟫🟫                  🟩🟩                           🟩🟩🟫🟩🟩                    █   ▄                          ")
        print("              🟫🟫                 🟩🟩🟩                        🟩🟩🟩🟫🟩🟩🟩                  █   ▐                    ")
        print("              🟫🟫                🟩🟩🟩                               🟫🟫                      ▐▇▄▄█▋                 ")
        print("              🟫🟫                                       ▊    ▊        🟫🟫                                   ")                                      
        print("                          █     █                         ▊____▊        🟫🟫                                🟩   🟩🟩                          ")
        print("                          ██▄▇▄█▋                                                                             🟩🟩🟫🟩               ")
        print("                                                                                                           🟩 🟩🟨🟫🟪                ")
        print("_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-|                  🟩 🟩🟫🟫🟫          ")
        print("_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-|                    🟩🟫🟫🟫🟫           ")    
        print("                                                                _                                           🟩 🟫____🟫                                                                                                ")
        print("                                                               |    |                                           🟫🟫🟫                                                          ")
        print("                        🟩🟩                             ███▄▉____▐▇▄                                            🟪🟪                        ")
        print("                      🟩🟩🟩🟩                                                                                 🟪🟪🟪           ")
        print("                     🟩🟩🟫🟩🟩                               🟩🟩                                     🟩🟨🟫🟫🟫🟫🟫🟪🟨🟩                            ")
        print("                   🟩🟩🟩🟫🟩🟩🟩                          🟩🟩🟩🟩                                  🟩🟩🟨🟫🟫🟪    🟨🟩🟩🟩                                                        🗿   ")
        print("                        🟫🟫             ▉ ▉               🟩🟩🟫🟩🟩                               🟩🟩    🟫🟪🟫   🟫     🟩🟩                              ")
        print("                        🟫🟫           ▐     ▐▇▄         🟩🟩🟩🟫🟩🟩🟩        █                             🟪🟫🟫🟫       🟩🟩           ")
        print("                        🟫🟫           ▉      ▐▇▄              🟫🟫             █    █                         🟪🟫🟨🟫       | |       ")
        print("                        🟫🟫          ▉        ▐▇▄             🟫🟫             ██▄▇▄█▋                        🟫🟪🟫🟫              ")
        print("                                        ▉____ ____▉            🟫🟫                                            🟨🟫🟫🟨                           ")
        print("         ▕▃▇█▄    ▄▇▄█                                         🟫🟫                                                 🟫🟫                         ")
        print("                                                     ██▄▇▄█▋                                                         🟫🟪                          ")
        print("                                                     █     █                                                         🟪🟪                   ")
        print("                                                     █                                                                                            ")
        print("                                                                                                                                         ")
        print("                 ⬅️  Back          ")

        time.sleep (4)

        path_six = False
    
        while path_six == False:
            path_6 = str(input("choose your direction: "))
    

            if path_6 == "Back":
                choice_6 = "deep_forest_2"
                path_six = True
                print (F"{GREEN}Time to go back!{RESET}")     
            
            
            else:
                print("error type again")
                path_six = False
    
        if path_six == True:
        
            p_position = choice_6



