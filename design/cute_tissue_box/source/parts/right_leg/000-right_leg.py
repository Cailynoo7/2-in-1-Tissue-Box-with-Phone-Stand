leg_x=param("right_leg_x",44.0)
leg_pivot_diameter=param("right_leg_pivot_diameter",6.4)
leg_pivot_length=param("right_leg_pivot_length",13.8)
leg_pivot_outer_y=param("right_leg_pivot_outer_y",-53.0)
leg_pivot_z=param("right_leg_pivot_z",13.0)
leg_flange_diameter=param("right_leg_flange_diameter",16.0)
leg_flange_thickness=param("right_leg_flange_thickness",14.0)
leg_flange_front_y=param("right_leg_flange_front_y",-56.0)
leg_root_clearance=param("right_leg_root_clearance",0.25)
leg_groove_diameter=param("right_leg_groove_diameter",5.0)
leg_groove_width=param("right_leg_groove_width",1.7)
leg_groove_y=param("right_leg_groove_y",-41.2)
leg_stem_diameter=param("right_leg_stem_diameter",16.0)
leg_extension=param("right_leg_extension",19.0)
shoe_width=param("right_leg_shoe_width",38.0)
shoe_height=param("right_leg_shoe_height",50.0)
shoe_thickness=param("right_leg_shoe_thickness",13.8)
shoe_z=param("right_leg_shoe_z",24.6)
shoe_edge_round=param("right_leg_shoe_edge_round",2.5)
shoe_plateau_depth=param("right_leg_shoe_plateau_depth",4.0)
shoe_tread_pitch=param("right_leg_tread_pitch",6.6)
shoe_tread_width=param("right_leg_tread_width",2.3)
shoe_tread_depth=param("right_leg_tread_depth",0.9)
shoe_tread_length=param("right_leg_tread_length",27.0)
pivot=Pos(leg_x,leg_pivot_outer_y+leg_pivot_length/2,leg_pivot_z)*Rot(90,0,0)*Cylinder(leg_pivot_diameter/2,leg_pivot_length)
groove_outer=Pos(leg_x,leg_groove_y,leg_pivot_z)*Rot(90,0,0)*Cylinder(leg_pivot_diameter/2,leg_groove_width)
groove_core=Pos(leg_x,leg_groove_y,leg_pivot_z)*Rot(90,0,0)*Cylinder(leg_groove_diameter/2,leg_groove_width+0.2)
pivot=pivot-(groove_outer-groove_core)
# Match the tray exterior: 170 x 105 outline, R28.5 corners, R22 bottom edge.
# Translate the cutting solid forward by the rotational running clearance.
flange_center_y=leg_flange_front_y+leg_flange_thickness/2
flange=Pos(leg_x,flange_center_y,leg_pivot_z)*Rot(90,0,0)*Cylinder(leg_flange_diameter/2,leg_flange_thickness)
tray_envelope=extrude(RectangleRounded(170,105,28.5),amount=23)
tray_bottom_edges=[e for e in tray_envelope.edges() if e.bounding_box().max.Z<0.01]
tray_envelope=fillet(tray_bottom_edges,radius=22)
flange=flange-(Pos(0,-leg_root_clearance,0)*tray_envelope)
shoe_back=-54.5-leg_extension
shoe_front=shoe_back-shoe_thickness
def section(y,z,width,height):
    return Plane(origin=(leg_x,y,z),x_dir=(1,0,0),z_dir=(0,-1,0))*SlotOverall(height,width,rotation=90)
# Full-size sole for four millimetres, then a smooth asymmetric ankle taper.
root_y=leg_flange_front_y+0.2
heel_y=shoe_front+shoe_plateau_depth
root_top=leg_pivot_z+leg_stem_diameter/2+0.05
root_bottom=leg_pivot_z-leg_stem_diameter/2-0.05
sole_top=shoe_z+shoe_height/2
sole_bottom=shoe_z-shoe_height/2
sections=[]
for station in range(11):
    u=station/10
    easing=u*u*(3-2*u)
    y=root_y+(heel_y-root_y)*u
    width=leg_stem_diameter+(shoe_width-leg_stem_diameter)*easing
    top=root_top+(sole_top-root_top)*easing
    bottom=root_bottom+(sole_bottom-root_bottom)*easing
    sections.append(section(y,(top+bottom)/2,width,top-bottom))
sections.append(section(shoe_front+shoe_plateau_depth/2,shoe_z,shoe_width,shoe_height))
sections.append(section(shoe_front,shoe_z,shoe_width,shoe_height))
boot=loft(sections=sections,ruled=False)

for row in (-2,-1,0,1,2):
    tread_z=shoe_z+row*shoe_tread_pitch
    tread_len=shoe_tread_length*(1-(abs(row)/3)**2)
    cutter=Pos(leg_x,shoe_front+shoe_tread_depth,tread_z)*Rot(90,0,0)*extrude(SlotOverall(tread_len,shoe_tread_width),amount=shoe_tread_depth+0.5)
    boot=boot-cutter
leg=pivot+flange+boot
leg.color=Color(0.94,0.94,0.91)
publish("right_leg",leg,"Right integrated phone shoe",material="pla")
