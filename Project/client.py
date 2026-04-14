import pygame
import sys
import random

pygame.init()

    #зображення для карток
IMAGES = {
    "камінь": pygame.transform.scale(
        pygame.image.load("kamin.png"), (100, 100)
    ),
    "папір": pygame.transform.scale(
        pygame.image.load("t1.png "), (100, 100)
    ),
    "ножиці": pygame.transform.scale(
        pygame.image.load("s1.png"), (100, 100)
    )
}


#ініціалізація вікна гри та кольорів
W, H = 800, 500
screen = pygame.display.set_mode((W, H))
pygame.display.set_caption("Карткова гра: Камінь-Папір-Ножиці")

WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
GRAY = (180, 180, 180)
GREEN = (0, 200, 0)

font = pygame.font.SysFont(None, 32)

#клас для карток, який зберігає тип картки, її зображення та позицію на екрані, а також має метод для відображення картки на поверхні
class Card:
    def __init__(self, type, x, y):
        self.type = type
        self.image = IMAGES[type]
        self.rect = self.image.get_rect(topleft=(x, y))

    def draw(self, surface):
        surface.blit(self.image, self.rect)

#клас для карток, який зберігає тип картки, її зображення та позицію на екрані, а також має метод для відображення картки на поверхні
class Player:
    def __init__(self):
        self.score = 0
        self.reset_deck()

    def reset_deck(self):
        types = ["камінь", "камінь", "папір", "папір", "ножиці", "ножиці"]
        self.cards = []
        for i, t in enumerate(types):
            self.cards.append(Card(t, 50 + i * 120, 400))

    def remove_card(self, index):
        return self.cards.pop(index)


class Game:
    def __init__(self):
        self.player = Player()
        self.computer = Player()
        self.round_number = 1
        self.max_rounds = 6
        self.result_text = ""
        self.game_over = False

    def draw(self):
        screen.fill(WHITE)

        if not self.game_over:
            text = f"Раунд {self.round_number}/6 | Ти: {self.player.score} Комп: {self.computer.score}"
        else:
            text = f"Гра завершена | Ти: {self.player.score} Комп: {self.computer.score}"

        score_text = font.render(text, True, BLACK)     #відображення тексту з рахунком та раундом
        screen.blit(score_text, (50, 50))

        result_label = font.render(self.result_text, True, GREEN)
        screen.blit(result_label, (50, 150))

        for card in self.player.cards:
            card.draw(screen)   #відображення карток гравця

    def handle_click(self, pos): #обробка кліків по картках гравця
        if self.game_over:
            return
#перевірка, чи клікнули по одній з карток гравця
        for i, card in enumerate(self.player.cards):
            if card.rect.collidepoint(pos):

                player_card = self.player.remove_card(i)   #видалення вибраної картки гравця
                comp_card = random.choice(self.computer.cards)
                self.computer.cards.remove(comp_card)

                result = self.determine_winner(player_card.type, comp_card.type)

                self.result_text = f"{player_card.type} vs {comp_card.type} → {result}"

                if self.round_number < self.max_rounds:
                    self.round_number += 1
                else:
                    self.game_over = True
                    self.finish_game()

                break
#визначення результату раунду та оновлення тексту результату
    def determine_winner(self, user, computer):
        if user == computer:
            return "Нічия"

        elif (user == "камінь" and computer == "ножиці") or \
             (user == "папір" and computer == "камінь") or \
             (user == "ножиці" and computer == "папір"):
            self.player.score += 1
            return "Ти виграв"

        else:
            self.computer.score += 1
            return "Комп виграв"
#визначення переможця гри після 6 раундів та оновлення тексту результату
    def finish_game(self):
        if self.player.score > self.computer.score:
            self.result_text += " | Ти переміг у грі!"
        elif self.player.score < self.computer.score:
            self.result_text += " | Комп переміг!"
        else:
            self.result_text += " | Нічия!"


game = Game()

running = True
while running:
    game.draw()

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
            pygame.quit()
            sys.exit()

        elif event.type == pygame.MOUSEBUTTONDOWN:
            game.handle_click(event.pos)

    pygame.display.flip()