#!/usr/bin/env python3
"""Randomly pick a Chengdu-common milk tea drink."""

from __future__ import annotations

import argparse
import random
from dataclasses import dataclass


@dataclass(frozen=True)
class Drink:
    brand: str
    name: str
    price: int
    tags: tuple[str, ...]
    reason: str


DRINKS = [
    Drink("茶百道", "豆乳玉麒麟", 17, ("milky", "tea", "topping", "low_sweet"), "成都本土连锁的熟脸，豆乳和茶底都稳。"),
    Drink("茶百道", "杨枝甘露", 18, ("fresh", "fruit", "sweet"), "芒果、柚子和奶感的经典组合，甜甜冰冰。"),
    Drink("书亦烧仙草", "书亦烧仙草", 14, ("milky", "topping", "sweet"), "小料存在感强，适合把奶茶当半份甜品喝。"),
    Drink("霸王茶姬", "伯牙绝弦", 16, ("fresh", "tea", "low_sweet"), "茶香清楚、奶感轻，适合不想太甜的下午。"),
    Drink("霸王茶姬", "万里木兰", 17, ("tea", "milky", "low_sweet"), "偏新中式鲜奶茶路线，茶味比普通奶茶更利落。"),
    Drink("蜜雪冰城", "珍珠奶茶", 8, ("milky", "topping", "sweet"), "预算友好，楼下高概率就有。"),
    Drink("蜜雪冰城", "冰鲜柠檬水", 5, ("fresh", "fruit", "low_sweet"), "严格说不是奶茶，但成都热起来时它很会救场。"),
    Drink("喜茶", "多肉葡萄", 29, ("fresh", "fruit", "sweet"), "果肉和茶底都有辨识度，适合想喝一杯存在感强的。"),
    Drink("喜茶", "烤黑糖波波牛乳", 25, ("milky", "topping", "sweet"), "黑糖、牛乳、波波的甜品型选手。"),
    Drink("茉莉奶白", "茉莉奶白", 18, ("fresh", "tea", "low_sweet"), "茉莉香气干净，适合想喝茶感但又不想太苦。"),
    Drink("CoCo都可", "鲜芋青稞牛奶", 16, ("milky", "topping"), "芋头和青稞带来软糯口感，小料党友好。"),
    Drink("古茗", "芝士多肉葡萄", 18, ("fresh", "fruit", "sweet"), "葡萄和芝士奶盖是稳妥组合，酸甜平衡。"),
    Drink("陈多多", "成都老盖碗奶茶", 16, ("local", "tea", "milky"), "名字和风味都很成都，适合今天想喝点本地感。"),
    Drink("丸摩堂", "芋泥啵啵奶茶", 18, ("local", "milky", "topping", "sweet"), "成都街头常见的轻松快乐款。"),
    Drink("李山山茶事", "瓦煲茉莉奶茶", 22, ("local", "tea", "milky", "low_sweet"), "偏成都网红茶事路线，有记忆点。"),
    Drink("李山山茶事", "桂花龙井奶茶", 23, ("local", "fresh", "tea"), "茶底和花香更突出，适合今天想喝得精致一点。"),
    Drink("阿嬷手作", "黑糖波霸鲜奶", 25, ("milky", "topping", "sweet"), "手作感和黑糖香都比较突出，适合今天想喝一杯厚实的。"),
    Drink("去茶山", "桂花乌龙鲜奶茶", 22, ("fresh", "tea", "milky", "low_sweet"), "茶香和花香都比较清，适合茶味在线但不压人的选择。"),
    Drink("锦城吃茶", "盖碗茶拿铁", 20, ("local", "tea", "milky"), "名字就带成都感，适合想喝一点城市记忆的时候。"),
    Drink("爷爷不泡茶", "荔枝冰酿", 18, ("fresh", "fruit", "tea", "low_sweet"), "果香清爽，茶底不闷，适合想换换口味的下午。"),
    Drink("KOI The", "黄金珍珠奶茶", 24, ("milky", "tea", "topping"), "珍珠口感是重点，适合想喝经典款但又想精致一点。"),
    Drink("奈雪的茶", "霸气葡萄", 29, ("fresh", "fruit", "sweet"), "水果存在感很强，适合今天想喝大杯、清爽、有果肉的。"),
    Drink("茶林涧", "竹香乌龙奶茶", 19, ("fresh", "tea", "milky", "low_sweet"), "偏清雅茶香路线，适合不想被奶和糖盖住茶味。"),
    Drink("煲珠公", "黑糖珍珠鲜奶", 18, ("milky", "topping", "sweet"), "黑糖珍珠是主角，适合想要一杯简单直接的甜。"),
    Drink("一点点", "四季春玛奇朵", 15, ("fresh", "tea", "low_sweet"), "稳定、便宜、茶味清楚，适合选择困难时回到经典。"),
    Drink("乐乐茶", "酪酪葡萄", 26, ("fresh", "fruit", "sweet"), "葡萄和酪酪的组合很适合想喝果茶但又想要奶香的人。"),
    Drink("树夏", "青提茉莉", 21, ("fresh", "fruit", "tea", "low_sweet"), "青提和茉莉都偏清爽，适合热天或饭后。"),
    Drink("林里", "山茶花乌龙", 22, ("fresh", "tea", "low_sweet"), "花香和乌龙茶底更轻盈，适合今天想喝得干净一点。"),
    Drink("ARTEASG", "新加坡拉茶", 23, ("milky", "tea", "sweet"), "南洋风味更浓，适合想从成都奶茶池里抽到一点异国感。"),
]

TAG_LABELS = {
    "fresh": "清爽",
    "milky": "奶香",
    "sweet": "甜口",
    "local": "成都感",
    "tea": "茶味明显",
    "fruit": "带水果",
    "topping": "有小料",
    "low_sweet": "少甜友好",
}


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="随机决定今天喝什么成都常见奶茶")
    parser.add_argument("--budget", type=int, default=25, help="预算上限，默认 25 元")
    parser.add_argument(
        "--mood",
        choices=["any", "fresh", "milky", "sweet", "local"],
        default="any",
        help="今天的状态：any/fresh/milky/sweet/local",
    )
    parser.add_argument(
        "--prefer",
        nargs="*",
        choices=["tea", "fruit", "topping", "low_sweet"],
        default=[],
        help="偏好，可多个：tea fruit topping low_sweet",
    )
    parser.add_argument("--list", action="store_true", help="只列出候选品牌和饮品")
    return parser.parse_args()


def labels(tags: tuple[str, ...]) -> str:
    return "、".join(TAG_LABELS[tag] for tag in tags)


def matching_pool(args: argparse.Namespace) -> tuple[list[Drink], bool]:
    def match(drink: Drink) -> bool:
        mood_ok = args.mood == "any" or args.mood in drink.tags
        prefer_ok = all(tag in drink.tags for tag in args.prefer)
        return drink.price <= args.budget and mood_ok and prefer_ok

    pool = [drink for drink in DRINKS if match(drink)]
    if pool:
        return pool, False

    relaxed_pool = [drink for drink in DRINKS if drink.price <= args.budget]
    if relaxed_pool:
        return relaxed_pool, True

    return list(DRINKS), True


def print_list() -> None:
    print("成都常见奶茶候选：")
    for drink in DRINKS:
        print(f"- {drink.brand}｜{drink.name}｜约 {drink.price} 元｜{labels(drink.tags)}")


def main() -> None:
    args = parse_args()
    if args.list:
        print_list()
        return

    pool, relaxed = matching_pool(args)
    drink = random.choice(pool)
    suffix = "（已放宽部分偏好）" if relaxed else ""
    print("今天喝这个：")
    print(f"{drink.brand}｜{drink.name}{suffix}")
    print(f"约 {drink.price} 元｜{labels(drink.tags)}")
    print(f"理由：{drink.reason}")


if __name__ == "__main__":
    main()
