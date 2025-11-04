import pygame
import sys

from network import Network

WIDTH = 700
HEIGHT = 600


class Window:
    def __init__(self, window_display):
        self._window = window_display

    @property
    def window(self):
        return self._window

    def draw_window(self, player, list_players):
        self.window.fill((255, 255, 255))  # Fill the screen with white
        player.draw(self.window)
        for player_index in list_players:
            player_to_draw = list_players[player_index]
            player_to_draw.draw(self.window)
        pygame.display.update()


def main():
    # Get server IP from command line argument or prompt user
    server_ip = "localhost"
    if len(sys.argv) > 1:
        server_ip = sys.argv[1]
    else:
        print("Enter server IP address (press Enter for localhost):")
        user_input = input().strip()
        if user_input:
            server_ip = user_input
    
    print(f"[CONNECTION] Connecting to server at {server_ip}...")
    
    # Initialize pygame window after getting server IP
    window = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption("Game")
    
    win = Window(window)
    n = Network(server_ip)
    clock = pygame.time.Clock()
    player = n.player
    
    if player is None:
        print("[ERROR] Failed to connect to server. Make sure the server is running.")
        pygame.quit()
        return
    
    while True:
        clock.tick(60)
        list_players = n.send(player)
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                return
        player.move()
        win.draw_window(player, list_players)


if __name__ == '__main__':
    main()
