leg_x=param("right_leg_x",44.0)
leg_pivot_diameter=param("right_leg_pivot_diameter",6.4)
leg_pivot_length=param("right_leg_pivot_length",14.8)
leg_pivot_outer_y=param("right_leg_pivot_outer_y",-56.5)
leg_pivot_z=param("right_leg_pivot_z",13.0)
leg_flange_front_y=param("right_leg_flange_front_y",-56.0)
leg_root_clearance=param("right_leg_root_clearance",0.25)
leg_groove_diameter=param("right_leg_groove_diameter",5.0)
leg_groove_width=param("right_leg_groove_width",1.7)
leg_groove_y=param("right_leg_groove_y",-43.7)
leg_stem_diameter=param("right_leg_stem_diameter",16.0)
leg_extension=param("right_leg_extension",19.0)
shoe_width=param("right_leg_shoe_width",34.2)
shoe_height=param("right_leg_shoe_height",45.0)
shoe_thickness=param("right_leg_shoe_thickness",12.42)
shoe_z=param("right_leg_shoe_z",22.504871)
shoe_edge_round=param("right_leg_shoe_edge_round",2.25)
shoe_plateau_depth=param("right_leg_shoe_plateau_depth",3.6)
shoe_instep_fullness=param("right_leg_shoe_instep_fullness",0.16)
shoe_tread_pitch=param("right_leg_tread_pitch",5.94)
shoe_tread_width=param("right_leg_tread_width",3.105)
shoe_tread_depth=param("right_leg_tread_depth",0.455)
shoe_tread_round=param("right_leg_tread_round",0.25)
shoe_tread_length=param("right_leg_tread_length",24.3)
pivot=Pos(leg_x,leg_pivot_outer_y+leg_pivot_length/2,leg_pivot_z)*Rot(90,0,0)*Cylinder(leg_pivot_diameter/2,leg_pivot_length)
groove_outer=Pos(leg_x,leg_groove_y,leg_pivot_z)*Rot(90,0,0)*Cylinder(leg_pivot_diameter/2,leg_groove_width)
groove_core=Pos(leg_x,leg_groove_y,leg_pivot_z)*Rot(90,0,0)*Cylinder(leg_groove_diameter/2,leg_groove_width+0.2)
pivot=pivot-(groove_outer-groove_core)
shoe_back=-54.5-leg_extension
shoe_front=shoe_back-shoe_thickness
def section(y,z,width,height):
    return Plane(origin=(leg_x,y,z),x_dir=(1,0,0),z_dir=(0,-1,0))*SlotOverall(height,width,rotation=90)
# Full-size sole for the specified plateau depth, then a smooth asymmetric ankle taper.
root_y=leg_flange_front_y-leg_root_clearance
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
    upper_easing=easing*easing/(easing*easing+(1-easing)*(1-easing))
    fullness_bump=16*u*u*(1-u)*(1-u)*(1-upper_easing)
    width_easing=upper_easing+0.4*shoe_instep_fullness*fullness_bump
    top_easing=upper_easing+shoe_instep_fullness*fullness_bump
    width=leg_stem_diameter+(shoe_width-leg_stem_diameter)*width_easing
    top=root_top+(sole_top-root_top)*top_easing
    bottom=root_bottom+(sole_bottom-root_bottom)*easing
    sections.append(section(y,(top+bottom)/2,width,top-bottom))
sections.append(section(shoe_front+shoe_plateau_depth/2,shoe_z,shoe_width,shoe_height))
sections.append(section(shoe_front,shoe_z,shoe_width,shoe_height))
boot=loft(sections=sections,ruled=False)
# Round the capsule outsole perimeter before engraving the tread.
front_edges=[edge for edge in boot.edges() if abs(edge.bounding_box().min.Y-shoe_front)<0.02 and abs(edge.bounding_box().max.Y-shoe_front)<0.02]
boot=fillet(front_edges,radius=shoe_edge_round)

for row in (-2,-1,0,1,2):
    tread_z=shoe_z+row*shoe_tread_pitch
    tread_len=shoe_tread_length*(1-(abs(row)/3)**2)
    rib_overlap=shoe_tread_depth/5
    rib=Pos(leg_x,shoe_front+rib_overlap,tread_z)*Rot(90,0,0)*extrude(SlotOverall(tread_len,shoe_tread_width),amount=shoe_tread_depth+rib_overlap)
    rib_front=shoe_front-shoe_tread_depth
    rib_edges=[e for e in rib.edges() if abs(e.bounding_box().min.Y-rib_front)<0.01 and abs(e.bounding_box().max.Y-rib_front)<0.01]
    rib=fillet(rib_edges,radius=shoe_tread_round)
    boot=boot+rib
leg=pivot+boot
leg.color=Color(0.94,0.94,0.91)
publish("right_leg",leg,"Right integrated phone shoe",material="pla")
