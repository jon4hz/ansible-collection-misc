// Red glow along the output edges, as a "this screen is shared" marker.
vec4 screen(vec2 uv) {
  vec4 c = umbriel_sample(uv);
  vec2 px = uv * umbriel_size.xy;
  float d = min(min(px.x, umbriel_size.x - px.x), min(px.y, umbriel_size.y - px.y));
  float glow = exp(-d / 10.0);
  return vec4(mix(c.rgb, vec3(1.0, 0.2, 0.25), glow), c.a);
}
