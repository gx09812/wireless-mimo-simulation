import numpy as np
# TOWER ENGINE
class TowerEngine:
    def __init__(self, radius=45, rows=6, cols=6):
        self.radius = radius
        self.rows = rows
        self.cols = cols
        self.centers = self._generate_hex_centers()
        self.towers = self._generate_towers()

    def _generate_hex_centers(self):
        centers = []
        for row in range(self.rows):
            for col in range(self.cols):
                x = col * (1.5 * self.radius)
                y = row * (np.sqrt(3) * self.radius)
                if col % 2 == 1:
                    y += (np.sqrt(3)/2) * self.radius
                centers.append((x - 200, y - 150))
        return centers

    def _generate_towers(self):
        tower_set = set()
        angles = [0, 120, 240]
        for cx, cy in self.centers:
            for a in angles:
                tx = cx + self.radius * np.cos(np.radians(a))
                ty = cy + self.radius * np.sin(np.radians(a))
                tower_set.add((round(tx, 5), round(ty, 5)))
        return np.array(list(tower_set))

    def get_signal_data(self, ux, uy):
        dists = np.sqrt((self.towers[:,0]-ux)**2 + (self.towers[:,1]-uy)**2)
        fading = np.random.uniform(0.8, 1.2)
        powers = (1000 / (dists**2 + 20)) * fading
        idxs = np.argsort(powers)[::-1][:3]
        return idxs, dists, powers