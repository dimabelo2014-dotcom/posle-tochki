# «После точки» — точка входа проекта.
# Сценарий разделён на отдельные файлы в game/chapters/.

define n = Character(None)
define a = Character("Ася", color="#E9A5C4")
define grandma = Character("Бабушка", color="#D9B58F")
define lera = Character("Лера", color="#D5A5C8")
define denis = Character("Денис", color="#AABAD4")
define teacher = Character("Преподаватель", color="#C8B2DC")

# Решения игрока сохраняются и будут влиять на будущие главы.
default courage = 0
default self_respect = 0
default asked_for_help = False
default was_honest = False
default accepted_support = False

# Временные фоновые заглушки. Позже заменим их полноценными иллюстрациями.
image bg uni_gate = Solid("#79627E")
image bg lecture_hall = Solid("#62576D")
image bg corridor = Solid("#4E465B")
image bg bus_stop = Solid("#39364B")
image bg warehouse = Solid("#514A57")
image bg supermarket = Solid("#85717B")
image bg grandma_kitchen = Solid("#8B7180")
image bg notebook = Solid("#594D67")

label start:
    jump chapter_01
