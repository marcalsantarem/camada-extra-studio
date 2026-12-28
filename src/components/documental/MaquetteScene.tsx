import { mix3, span, valueAt } from "../../lib/globo";
import type { SceneOf } from "../../schema/documental.types";
import { Objeto } from "./objetos";
import { Pedestal, useMs, View } from "./palco";

export const MaquetteScene: React.FC<{ s: SceneOf<"maquette"> }> = ({ s }) => {
  const ms = useMs();
  // duas chaves = travelling contínuo; três ou mais = movimento com paradas suaves
  const { a, b, t } = span(s.camera, ms, s.camera.length === 2 ? (x) => x : undefined);
  const p = mix3(a.position, b.position, t);
  const alvo = mix3(a.target, b.target, t);
  const nivel = valueAt(s.mood.level, ms);
  // apagar o foco leva junto a luz ambiente, senão a maquete nunca fica no escuro
  const amb = s.mood.ambient * Math.min(1, 0.12 + 1.4 * nivel);
  return (
    <View p={p} t={alvo} fov={s.fov} blur={s.blur} focus={s.focusAt}>
      <Pedestal vazio={s.base.shape === "none"} r={s.base.radius} box={s.base.shape === "box" ? [s.base.size[0], 1, s.base.size[1]] : undefined} top={s.base.color} key_={s.mood.key} keyI={nivel} rim={s.mood.rim} amb={amb} focus={s.mood.focus} ang={s.mood.angle} feixe={s.mood.beam} fundo={s.mood.background}>
        {s.objects.map((o, i) => <Objeto key={i} o={o} cam={p} />)}
      </Pedestal>
    </View>
  );
};
