leg_x=param("left_leg_x",-44.0)
leg_pivot_diameter=param("left_leg_pivot_diameter",6.4)
leg_stem_diameter=param("left_leg_stem_diameter",9.0)
leg_extension=param("left_leg_extension",19.0)
shoe_width=param("left_leg_shoe_width",29.0)
shoe_height=param("left_leg_shoe_height",40.0)
shoe_thickness=param("left_leg_shoe_thickness",6.0)
shoe_z=param("left_leg_shoe_z",20.0)
shoe_tread_pitch=param("left_leg_tread_pitch",6.6)
shoe_tread_width=param("left_leg_tread_width",1.5)
shoe_tread_depth=param("left_leg_tread_depth",0.9)
shoe_tread_length=param("left_leg_tread_length",22.0)
leg_pivot_length=param("left_leg_pivot_length",8.0)
pivot=Pos(leg_x,-51.0,13)*Rot(90,0,0)*Cylinder(leg_pivot_diameter/2,leg_pivot_length)
stem=Pos(leg_x,-54.5-leg_extension/2,13)*Rot(90,0,0)*Cylinder(leg_stem_diameter/2,leg_extension)
heel=Pos(leg_x,-54.5-leg_extension,shoe_z)*Sphere(leg_stem_diameter/2)
shoe_front=-54.5-leg_extension-shoe_thickness
shoe=Pos(leg_x,-54.5-leg_extension,shoe_z)*Rot(90,0,0)*extrude(Ellipse(shoe_width/2,shoe_height/2),amount=shoe_thickness)
for row in (-2,-1,0,1,2):
    tread_z=shoe_z+row*shoe_tread_pitch
    tread_len=shoe_tread_length*(1-(abs(row)/3)**2)
    cutter=Pos(leg_x,shoe_front+shoe_tread_depth,tread_z)*Rot(90,0,0)*extrude(SlotOverall(tread_len,shoe_tread_width),amount=shoe_tread_depth+0.5)
    shoe=shoe-cutter
leg=pivot+stem+heel+shoe
leg.color=Color(0.94,0.94,0.91)
publish("left_leg",leg,"Left phone shoe",material="pla")