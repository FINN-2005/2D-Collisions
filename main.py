from things import *


class run(APP):
    def setup(self):
        self.group = Group()


        '''Uncomment the ones you wanna try out, move with wasd'''

        # self.player = Circle(50, V2(APP.HW-100, APP.HH), self.group)
        # self.player = Rect(V2(APP.HW-100, APP.HH), V2(100, 100), self.group)
        self.player = Polygon([V2(APP.HW,APP.HH - 50), V2(APP.HW - 50,APP.HH + 50), V2(APP.HW + 50,APP.HH + 50)], V2(APP.HW-100, APP.HH), self.group)

        # self.obstacle = Circle(50, V2(APP.HW+100, APP.HH), self.group)
        # self.obstacle = Rect(V2(APP.HW+100, APP.HH), V2(100, 100), self.group)
        self.obstacle = Polygon([V2(APP.HW,APP.HH - 100), V2(APP.HW - 100,APP.HH + 100), V2(APP.HW + 100,APP.HH + 100)], V2(APP.HW+100, APP.HH), self.group)

    def update(self):
        self.group.update(self.dt)
        direction = get_2d_input_dir()
        self.player.move(direction, self.dt)

        if type(self.obstacle) == Circle:
            if self.player.check_collision_circle(self.obstacle): self.player.resolve_collision_circle(self.obstacle)
        elif type(self.obstacle) == Rect:
            if self.player.check_collision_rect(self.obstacle): self.player.resolve_collision_rect(self.obstacle)
        elif type(self.obstacle) == Polygon:
            if self.player.check_collision_polygon(self.obstacle): self.player.resolve_collision_polygon(self.obstacle)

    def draw(self):
        self.group.draw()



run()
