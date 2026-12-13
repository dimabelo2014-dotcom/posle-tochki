# «После точки» — точка входа проекта.
# Сценарий разделён на отдельные файлы в game/chapters/.

define n = Character(None)
define a = Character("Ася", color="#E9A5C4")
define grandma = Character("Бабушка", color="#D9B58F")
define lera = Character("Лера", color="#D5A5C8")
define denis = Character("Денис", color="#AABAD4")

define clerk = Character("Сотрудница приёмной комиссии", color="#C9B2DB")
define manager = Character("Старшая смены", color="#D9B58F")
define mira = Character("Мира", color="#C5B5E4")
define curator = Character("Марина Сергеевна", color="#B7C7DA")
define elena = Character("Елена Сергеевна", color="#B5C9DA")
define artem = Character("Артём", color="#C7C4E4")
define classmate = Character("Одноклассник", color="#D8B9C9")
define psychologist = Character("Школьный психолог", color="#B5C9D8")
define parent_artem = Character("Мама Артёма", color="#D9B58F")

default research_done = False
default admissions_visit = False
default chose_preparation = False
default asked_about_support = False
default has_new_friend = False
default joined_group = False
default spoke_in_class = False
default student_trust = 0
default school_team = False
default practice_notes = False
default asked_mentor = False
default kept_boundaries = False
default classroom_plan = False
default student_voice = False
default self_care = False
default family_informed = False

image bg bedroom_morning = Solid("#76647D")
image bg library = Solid("#695E78")
image bg admissions_office = Solid("#786C83")
image bg campus_hall = Solid("#625A70")
image bg bus_morning = Solid("#87758A")
image bg small_room_evening = Solid("#594D67")
image bg bakery_shift = Solid("#8A6F70")
image bg new_university_gate = Solid("#776B86")
image bg classroom_morning = Solid("#6B657B")
image bg campus_cafe = Solid("#8A788C")
image bg library_evening = Solid("#5C526D")
image bg lecture_room_sunset = Solid("#65556F")
image bg school_gate = Solid("#756D7D")
image bg school_corridor = Solid("#6B6275")
image bg school_classroom = Solid("#7A7185")
image bg school_yard = Solid("#6B786D")
image bg staff_room = Solid("#84768C")
image bg evening_bus = Solid("#4F465D")
image bg counselor_office = Solid("#777187")
image bg class_circle = Solid("#7A6E83")
image bg school_library = Solid("#62596F")
image bg home_evening = Solid("#645267")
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
