tray_width=param("tray_width",170.0)
tray_depth=param("tray_depth",105.0)
tray_height=param("tray_height",23.0)
tray_wall=param("tray_wall",2.4)
tray_corner_radius=param("tray_corner_radius",28.5)
tray_floor=param("tray_floor",2.8)
tray_bottom_edge_radius=param("tray_bottom_edge_radius",5.0)
leg_socket_diameter=param("leg_socket_diameter",7.0)
leg_socket_spacing=param("leg_socket_spacing",88.0)
leg_socket_z=param("leg_socket_z",13.0)
leg_socket_cut_length=param("leg_socket_cut_length",12.5)
leg_bearing_diameter=param("leg_bearing_diameter",11.5)
leg_bearing_inner_y=param("leg_bearing_inner_y",-48.5)
leg_bearing_length=param("leg_bearing_length",6.0)
leg_support_sleeve_diameter=param("leg_support_sleeve_diameter",9.4)
leg_support_sleeve_inner_y=param("leg_support_sleeve_inner_y",-44.85)
leg_clip_relief_diameter=param("leg_clip_relief_diameter",9.5)
leg_clip_relief_y=param("leg_clip_relief_y",-43.7)
leg_clip_relief_length=param("leg_clip_relief_length",1.9)
leg_root_collar_diameter=param("leg_root_collar_diameter",16.0)
leg_root_collar_front_y=param("leg_root_collar_front_y",-56.0)
leg_root_collar_length=param("leg_root_collar_length",12.5)
tray_lip_height=param("tray_lip_height",7.0)
tray_lip_clearance=param("tray_lip_clearance",0.3)
outer=extrude(RectangleRounded(tray_width,tray_depth,tray_corner_radius),amount=tray_height)
bottom_edges=[e for e in outer.edges() if e.bounding_box().max.Z<0.01]
outer=fillet(bottom_edges,radius=tray_bottom_edge_radius)
for x in (-leg_socket_spacing/2,leg_socket_spacing/2):
    root_collar=Pos(x,leg_root_collar_front_y+leg_root_collar_length/2,leg_socket_z)*Rot(90,0,0)*Cylinder(leg_root_collar_diameter/2,leg_root_collar_length)
    # Keep only the exterior of the full root cylinder; its lower edge meets the rounded tray skin.
    exterior_collar=root_collar-outer
    outer=outer+exterior_collar
inner=Pos(0,0,tray_floor)*extrude(RectangleRounded(tray_width-2*tray_wall,tray_depth-2*tray_wall,tray_corner_radius-tray_wall),amount=tray_height+1)
inner_bottom_edges=[e for e in inner.edges() if abs(e.bounding_box().max.Z-tray_floor)<0.01]
inner=fillet(inner_bottom_edges,radius=tray_bottom_edge_radius-tray_wall)
tray=outer-inner
lip_outer_w=tray_width-2*tray_wall-2*tray_lip_clearance
lip_outer_d=tray_depth-2*tray_wall-2*tray_lip_clearance
lip_inner_w=lip_outer_w-2*tray_wall
lip_inner_d=lip_outer_d-2*tray_wall
flange=Pos(0,0,tray_height-2)*extrude(RectangleRounded(tray_width,tray_depth,tray_corner_radius)-RectangleRounded(lip_inner_w,lip_inner_d,tray_corner_radius-2*tray_wall-tray_lip_clearance),amount=2)
lip=Pos(0,0,tray_height)*extrude(RectangleRounded(lip_outer_w,lip_outer_d,tray_corner_radius-tray_wall-tray_lip_clearance)-RectangleRounded(lip_inner_w,lip_inner_d,tray_corner_radius-2*tray_wall-tray_lip_clearance),amount=tray_lip_height)
tray=tray+flange+lip
for x in (-leg_socket_spacing/2,leg_socket_spacing/2):
    bearing_blank=Pos(x,leg_bearing_inner_y-leg_bearing_length/2,leg_socket_z)*Rot(90,0,0)*Cylinder(leg_bearing_diameter/2,leg_bearing_length)
    tray=tray+(bearing_blank & inner)
    sleeve_start=leg_bearing_inner_y-0.2
    sleeve_length=leg_support_sleeve_inner_y-sleeve_start
    sleeve=Pos(x,(sleeve_start+leg_support_sleeve_inner_y)/2,leg_socket_z)*Rot(90,0,0)*Cylinder(leg_support_sleeve_diameter/2,sleeve_length)
    tray=tray+sleeve
    bore=Pos(x,-tray_depth/2+tray_wall/2+1,leg_socket_z)*Rot(90,0,0)*Cylinder(leg_socket_diameter/2,leg_socket_cut_length)
    tray=tray-bore
    # Local pocket clears the retaining ring without thinning the outer sole wall.
    relief=Pos(x,leg_clip_relief_y,leg_socket_z)*Rot(90,0,0)*Cylinder(leg_clip_relief_diameter/2,leg_clip_relief_length)
    tray=tray-relief
tray.color=Color(0.94,0.73,0.76)
publish("tray",tray,"Pink tray",material="pla")