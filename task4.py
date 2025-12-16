class Comment:
    def __init__(self, text, author):
        self.text = text
        self.author = author
        self.replies = []
        self.is_deleted = False

    def add_reply(self, reply):
        # Додаємо нову відповідь до списку
        self.replies.append(reply)

    def remove_reply(self):
        # Змінюємо текст коментаря та встановлюємо прапорець видалення
        self.text = "Цей коментар було видалено."
        self.is_deleted = True

    def display(self, level=0):
        # Формуємо відступ відповідно до рівня вкладеності
        indent = "    " * level

        # Виводимо коментар
        if self.is_deleted:
            print(f"{indent}{self.text}")
        else:
            print(f"{indent}{self.author}: {self.text}")

        # Рекурсивно виводимо всі відповіді
        for reply in self.replies:
            reply.display(level + 1)


if __name__ == "__main__":
    root_comment = Comment("Яка чудова книга!", "Бодя")
    reply1 = Comment("Книга повне розчарування :(", "Андрій")
    reply2 = Comment("Що в ній чудового?", "Марина")

    root_comment.add_reply(reply1)
    root_comment.add_reply(reply2)

    reply1_1 = Comment(
        "Не книжка, а перевели купу паперу ні нащо...", "Сергій"
    )
    reply1.add_reply(reply1_1)

    # Видаляємо коментар
    reply1.remove_reply()

    root_comment.display()
