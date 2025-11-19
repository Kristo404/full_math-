const geometry = new THREE.BufferGeometry()
                            .setFromPoints(vertices):
const material = new THREE.PointsMaterial(
    {color: 0xee5282, blending:
                    THREE.AditiveBlending, size: 3 } );
const particles = new THREE.Points(geometry, material);
particles.position.x -= 600/2;
particles.position.y += 552/2;
screen.add(particles);
gsap.fromTo(screen,rotation, {y: -0.2}, {
    y: 0.2, repeat:-1,
    yoyo: true, ease: 'power2.inOut',
    duration: 3
});
