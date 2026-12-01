import pygame

# 初始化UI窗口、颜色、时钟
def ui_init():
    """
    调用：screen, clock, color = ui_init()
    返回：画布、时钟、颜色集合
    """
    pygame.init()
    WIDTH = 600
    HEIGHT = 400
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption("贪吃蛇")
    clock = pygame.time.Clock()
    # 颜色定义
    BLACK = (0, 0, 0)
    WHITE = (255, 255, 255)
    RED = (255, 0, 0)
    GREEN = (0, 255, 0)
    GRID_COLOR = (40, 40, 40) # 网格浅灰
    GRID_SIZE = 20
    return screen, clock, (BLACK, WHITE, RED, GREEN, GRID_COLOR, GRID_SIZE)


def draw_game(screen, snake_body, food_pos, score, color_set):
    """
    【核心对接函数，后端调用】
    :param screen: 画布对象
    :param snake_body: list[(x,y)] 蛇身体坐标列表
    :param food_pos: tuple(x,y) 食物坐标
    :param score: int 分数
    :param color_set: 颜色元组，ui_init返回的
    """
    BLACK, WHITE, RED, GREEN, GRID_COLOR, GRID_SIZE = color_set
    # 填充背景
    screen.fill(BLACK)

    # 新增：绘制网格线
    for x in range(0, 600, GRID_SIZE):
        pygame.draw.line(screen, GRID_COLOR, (x, 0), (x, 400))
    for y in range(0, 400, GRID_SIZE):
        pygame.draw.line(screen, GRID_COLOR, (0, y), (600, y))

    # 画蛇
    for pos in snake_body:
        pygame.draw.rect(screen, GREEN, (pos[0], pos[1], 20, 20))
    # 画食物
    pygame.draw.rect(screen, RED, (food_pos[0], food_pos[1], 20, 20))
    # 渲染分数文字
    font = pygame.font.Font(None, 35)
    score_text = font.render(f"Score: {score}", True, WHITE)
    screen.blit(score_text, (10, 10))
    # 更新画面
    pygame.display.update()


def draw_start_text(screen, color_set):
    """绘制开始提示文字：按空格开始游戏"""
    BLACK, WHITE, RED, GREEN, GRID_COLOR, GRID_SIZE = color_set
    font = pygame.font.Font(None, 45)
    text = font.render("Press SPACE to Start", True, WHITE)
    screen.blit(text, (120, 170))
    pygame.display.update()


def draw_gameover_text(screen, color_set, score):
    """绘制游戏结束文字，显示最终分数"""
    BLACK, WHITE, RED, GREEN, GRID_COLOR, GRID_SIZE = color_set
    font = pygame.font.Font(None, 45)
    text1 = font.render("Game Over!", True, RED)
    text2 = font.render(f"Final Score: {score}", True, WHITE)
    screen.blit(text1, (200, 140))
    screen.blit(text2, (170, 190))
    pygame.display.update()


def get_ui_event():
    """
    获取窗口事件（按键、关闭窗口），交给后端处理
    返回event列表
    """
    return pygame.event.get()


# 本地自测代码
if __name__ == "__main__":
    screen, clock, color = ui_init()
    test_snake = [(100,100), (80,100), (60,100)]
    test_food = (200,200)
    test_score = 10
    state = "start"
    # 提前加载字体，防止闪退
    try:
        font35 = pygame.font.SysFont("simhei", 35)
        font45 = pygame.font.SysFont("simhei", 45)
    except:
        font35 = pygame.font.Font(None, 35)
        font45 = pygame.font.Font(None, 45)

    while True:
        event_list = get_ui_event()
        for e in event_list:
            if e.type == pygame.QUIT:
                pygame.quit()
                exit()
            if e.type == pygame.KEYDOWN:
                if e.key == pygame.K_SPACE:
                    if state == "start":
                        state = "run"
                    elif state == "run":
                        state = "over"
                    elif state == "over":
                        state = "start"

        if state == "start":
            BLACK, WHITE, RED, GREEN, GRID_COLOR, GRID_SIZE = color
            text = font45.render("Press SPACE to Start", True, WHITE)
            screen.blit(text, (120, 170))
            pygame.display.update()
        elif state == "run":
            draw_game(screen, test_snake, test_food, test_score, color)
        elif state == "over":
            BLACK, WHITE, RED, GREEN, GRID_COLOR, GRID_SIZE = color
            text1 = font45.render("Game Over!", True, RED)
            text2 = font45.render(f"Final Score: {test_score}", True, WHITE)
            screen.blit(text1, (200, 140))
            screen.blit(text2, (170, 190))
            pygame.display.update()

        clock.tick(30)
