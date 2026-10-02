shell_width=param("shell_width",170.0)
shell_depth=param("shell_depth",105.0)
shell_height=param("shell_height",72.0)
shell_bottom=param("shell_bottom",23.0)
shell_wall=param("shell_wall",2.4)
shell_corner_radius=param("shell_corner_radius",28.5)
shell_roof_radius=param("shell_roof_radius",22.0)
shell_roof_thickness=param("shell_roof_thickness",2.4)
slot_length=param("slot_length",74.0)
slot_width=param("slot_width",18.0)
slot_y=param("slot_y",0.0)
arm_socket_diameter=param("arm_socket_diameter",7.0)
arm_socket_z=param("arm_socket_z",54.0)
arm_bearing_diameter=param("arm_bearing_diameter",14.0)
arm_bearing_depth=param("arm_bearing_depth",2.4)
top_ball_diameter=param("top_ball_diameter",19.5)
top_ball_x=param("top_ball_x",52.0)
top_ball_y=param("top_ball_y",-34.0)
top_ball_center_z=param("top_ball_center_z",101.5)
outer=Pos(0,0,shell_bottom)*extrude(RectangleRounded(shell_width,shell_depth,shell_corner_radius),amount=shell_height)
top_edges=[e for e in outer.edges() if e.bounding_box().min.Z>shell_bottom+shell_height-0.01]
outer=fillet(top_edges,radius=shell_roof_radius)
cavity=Pos(0,0,shell_bottom-2)*extrude(RectangleRounded(shell_width-2*shell_wall,shell_depth-2*shell_wall,shell_corner_radius-shell_wall),amount=shell_height-shell_roof_thickness+2)
inner_top=shell_bottom+shell_height-shell_roof_thickness
inner_top_edges=[e for e in cavity.edges() if e.bounding_box().min.Z>inner_top-0.01]
cavity=fillet(inner_top_edges,radius=shell_roof_radius-shell_wall)
shell=outer-cavity
slot=Pos(0,slot_y,shell_bottom+shell_height-shell_roof_thickness-1)*extrude(SlotOverall(slot_length,slot_width),amount=shell_roof_thickness+3)
shell=shell-slot
for side in (-1,1):
    bearing=Pos(side*(shell_width/2-shell_wall-arm_bearing_depth/2),0,arm_socket_z)*Rot(0,90,0)*Cylinder(arm_bearing_diameter/2,arm_bearing_depth)
    shell=shell+bearing
    bore=Pos(side*(shell_width/2-(shell_wall+arm_bearing_depth)/2),0,arm_socket_z)*Rot(0,90,0)*Cylinder(arm_socket_diameter/2,shell_wall+arm_bearing_depth+2)
    shell=shell-bore
ball_blank=Pos(top_ball_x,top_ball_y,top_ball_center_z)*Sphere(top_ball_diameter/2)
# Trim the portion inside the rounded outer envelope, keeping the ball as its own object.
bobble=ball_blank-outer
shell.color=Color(0.96,0.95,0.87)
bobble.color=Color(0.96,0.78,0.82)
publish("shell",shell,"Cream shell",material="pla")
publish("top_ball",bobble,"Top accent ball",material="pla")