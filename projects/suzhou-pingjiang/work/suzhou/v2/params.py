import bpy
s=bpy.context.scene
for obj,props in [(s.render,'engine resolution_x resolution_y resolution_percentage use_persistent_data use_motion_blur use_simplify'),(s.cycles,'device samples adaptive_threshold adaptive_min_samples use_denoising denoiser max_bounces glossy_bounces diffuse_bounces transmission_bounces transparent_max_bounces volume_bounces caustics_reflective caustics_refractive sample_clamp_direct sample_clamp_indirect')]:print('QC',[(k,getattr(obj,k))for k in props.split()])
