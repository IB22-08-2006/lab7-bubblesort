"""Terminal and pygame visualizations for bubble sort."""

from __future__ import annotations

import os
import platform
import time
from typing import List, Optional, Sequence, Tuple

from sorting import bubble_sort_in_place


def _clear_terminal() -> None:
    command = "cls" if platform.system().lower().startswith("win") else "clear"
    os.system(command)


def display_list(
    arr: Sequence[int],
    compared: Optional[Tuple[int, int]] = None,
    sorted_from: Optional[int] = None,
    delay: float = 0.3,
) -> None:
    """Render one terminal frame with optional colors and delay.

    - Red values are currently compared.
    - Green values are already in the sorted suffix.
    """
    _clear_terminal()

    parts: List[str] = []
    for idx, value in enumerate(arr):
        token = str(value)

        if sorted_from is not None and idx >= sorted_from:
            token = f"\033[92m{token}\033[0m"

        if compared is not None and idx in compared:
            token = f"\033[91m{token}\033[0m"

        parts.append(token)

    print("[" + ", ".join(parts) + "]")
    print("Controls: Ctrl+C to stop terminal visualization")
    time.sleep(delay)


def run_terminal_bubble_visualization(arr: List[int], delay: float = 0.3) -> int:
    """Animate bubble sort in terminal and sort arr in place."""

    def on_compare(
        current: Sequence[int], left: int, right: int, sorted_from: int
    ) -> None:
        display_list(
            current, compared=(left, right), sorted_from=sorted_from, delay=delay
        )

    passes = bubble_sort_in_place(arr, on_compare=on_compare)
    display_list(arr, compared=None, sorted_from=0, delay=delay)
    return passes


def run_pygame_bubble_visualization(arr: List[int], delay_ms: int = 100) -> int:
    """Visualize bubble sort in pygame with pause/quit/speed controls."""
    try:
        import pygame
    except ImportError as exc:
        raise RuntimeError(
            "pygame is not installed. Install it with: python3 -m pip install pygame"
        ) from exc

    width = 1000
    height = 600
    bar_scale = 5

    pygame.init()
    screen = pygame.display.set_mode((width, height))
    pygame.display.set_caption("Bubble Sort Visualization")
    clock = pygame.time.Clock()
    font = pygame.font.SysFont(None, 24)

    paused = False
    running = True
    current_delay = max(1, delay_ms)
    passes = 0

    def draw_bars(compared: Optional[Tuple[int, int]], sorted_from: int) -> None:
        screen.fill((18, 18, 18))

        bar_width = max(1, width // max(1, len(arr)))

        for i, val in enumerate(arr):
            x = i * bar_width
            bar_height = val * bar_scale
            y = height - bar_height

            color = (235, 235, 235)
            if i >= sorted_from:
                color = (78, 201, 126)
            if compared is not None and i in compared:
                color = (232, 72, 85)

            pygame.draw.rect(screen, color, (x, y, max(1, bar_width - 1), bar_height))

        info = (
            f"SPACE: pause/resume | ESC/Q: quit | +/-: speed | "
            f"delay={current_delay}ms"
        )
        text = font.render(info, True, (210, 210, 210))
        screen.blit(text, (10, 10))
        pygame.display.update()

    def process_events() -> bool:
        nonlocal paused, running, current_delay

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.KEYDOWN:
                if event.key in (pygame.K_ESCAPE, pygame.K_q):
                    running = False
                elif event.key == pygame.K_SPACE:
                    paused = not paused
                elif event.key in (pygame.K_PLUS, pygame.K_EQUALS, pygame.K_KP_PLUS):
                    current_delay = min(1000, current_delay + 10)
                elif event.key in (pygame.K_MINUS, pygame.K_KP_MINUS):
                    current_delay = max(1, current_delay - 10)

        return running

    n = len(arr)

    try:
        for i in range(n):
            swaps = 0
            sorted_from = n - i

            for j in range(0, n - i - 1):
                while paused and running:
                    if not process_events():
                        break
                    draw_bars((j, j + 1), sorted_from)
                    clock.tick(60)

                if not process_events() or not running:
                    break

                draw_bars((j, j + 1), sorted_from)
                pygame.time.delay(current_delay)

                if arr[j] > arr[j + 1]:
                    arr[j], arr[j + 1] = arr[j + 1], arr[j]
                    swaps += 1

            passes += 1
            if not running or swaps == 0:
                break

        while running:
            process_events()
            draw_bars(None, 0)
            clock.tick(60)

    finally:
        pygame.quit()

    return passes
