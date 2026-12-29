import modules.mapcss_lib as mapcss
import regex as re # noqa

from plugins.Plugin import with_options # noqa
from plugins.PluginMapCSS import PluginMapCSS


class Ac3_indoor(PluginMapCSS):
    # ------------------------------- IMPORTANT -------------------------------
    # This file is generated automatically and should not be modified directly.
    # Instead, modify the source mapcss file and regenerate this Python script.
    # -------------------------------------------------------------------------



    def init(self, logger):
        super().init(logger)
        tags = capture_tags = {} # noqa
        self.errors[90321] = self.def_class(item = 9032, level = 2, tags = mapcss.list_('indoor', 'highway', 'fix:chair'), title = {'en': 'highway=corridor que cambia de nivel: si es una escalera, debe ser highway=steps'}, detail = mapcss.tr('Esta línea de pasillo tiene un level con varios pisos (rango o lista), es decir, une pisos. Si es una escalera y se deja como highway=corridor, las rutas en silla de ruedas la usan como si fuera plana.'), fix = mapcss.tr('Si es una escalera, cambiar a highway=steps y dejar el mismo level en rango (por ejemplo 0-0.5). Si es una rampa, usar highway=corridor con incline=*. Si es el ascensor, usar un nodo highway=elevator.'), resource = 'https://wiki.openstreetmap.org/wiki/Simple_Indoor_Tagging')
        self.errors[90322] = self.def_class(item = 9032, level = 2, tags = mapcss.list_('indoor', 'highway'), title = {'en': 'repeat_on en una línea de ruteo: los ruteadores no lo leen'}, fix = mapcss.tr('Dibujar una línea de ruteo por cada piso, cada una con su level, y quitar repeat_on de la línea.'), detail = mapcss.tr('repeat_on sirve para muros, puertas, ventanas y cuartos que se repiten igual en varios pisos, y lo leen los visores indoor. Pero Valhalla y los demás ruteadores no lo leen: para ellos esta línea solo existe en su level.'), resource = 'https://wiki.openstreetmap.org/wiki/Key:repeat_on')
        self.errors[90323] = self.def_class(item = 9032, level = 3, tags = mapcss.list_('indoor', 'highway'), title = {'en': 'highway=corridor sin level'}, fix = mapcss.tr('Agregar level=* (0 para el primer piso, según Simple Indoor Tagging; level:ref para el nombre que usa el edificio).'), detail = mapcss.tr('Sin level, el ruteador y los visores indoor no saben en qué piso está el pasillo.'), resource = 'https://wiki.openstreetmap.org/wiki/Simple_Indoor_Tagging')
        self.errors[90324] = self.def_class(item = 9032, level = 2, tags = mapcss.list_('indoor', 'geom'), title = {'en': 'indoor=room, corridor o area en una línea abierta: debe ser un área cerrada'}, fix = mapcss.tr('Si es el camino por donde se camina, cambiar a highway=corridor con level. Si es el espacio, cerrar el área. Si es una línea vieja que sobra, borrarla.'), detail = mapcss.tr('indoor=room, corridor y area describen espacios, así que van en áreas cerradas. Una línea abierta con estas etiquetas no la dibuja ningún visor indoor y no sirve para rutear.'), resource = 'https://wiki.openstreetmap.org/wiki/Simple_Indoor_Tagging')
        self.errors[90325] = self.def_class(item = 9032, level = 3, tags = mapcss.list_('indoor', 'highway', 'fix:chair'), title = {'en': 'highway=steps con un solo level: una escalera une dos niveles'}, fix = mapcss.tr('Poner el rango de niveles que une (level=0-0.5, 0.5-1…). Si es el descanso, cambiar a highway=corridor con el level del descanso.'), detail = mapcss.tr('Un tramo de escalera va de un nivel a otro, así que su level debe ser un rango o una lista (por ejemplo 0-0.5 o 0;1). Con un solo nivel, el ruteador no sabe a qué piso lleva. Si es el paso plano de un descanso, no es escalera.'), resource = 'https://wiki.openstreetmap.org/wiki/Simple_Indoor_Tagging')

        self.re_36f21e91 = re.compile(r';|[0-9]-')
        self.re_7a5b2736 = re.compile(r'\.')
        self.re_7b29700c = re.compile(r'^(room|corridor|area)$')
        self.re_7bbd0b00 = re.compile(r'^(corridor|footway|steps|path|elevator)$')


    def way(self, data, tags, nds):
        capture_tags = {}
        keys = tags.keys()
        err = []


        # way[highway=corridor][level=~/;|[0-9]-/]
        if ('highway' in keys and 'level' in keys):
            match = False
            if not match:
                capture_tags = {}
                try: match = ((mapcss._tag_capture(capture_tags, 0, tags, 'highway') == mapcss._value_capture(capture_tags, 0, 'corridor')) and (mapcss.regexp_test(mapcss._value_capture(capture_tags, 1, self.re_36f21e91), mapcss._tag_capture(capture_tags, 1, tags, 'level'))))
                except mapcss.RuleAbort: pass
            if match:
                # -osmoseTags:list("indoor","highway","fix:chair")
                # -osmoseDetail:tr("Esta línea de pasillo tiene un level con varios pisos (rango o lista), es decir, une pisos. Si es una escalera y se deja como highway=corridor, las rutas en silla de ruedas la usan como si fuera plana.")
                # -osmoseFix:tr("Si es una escalera, cambiar a highway=steps y dejar el mismo level en rango (por ejemplo 0-0.5). Si es una rampa, usar highway=corridor con incline=*. Si es el ascensor, usar un nodo highway=elevator.")
                # -osmoseItemClassLevel:"9032/90321/2"
                # -osmoseResource:"https://wiki.openstreetmap.org/wiki/Simple_Indoor_Tagging"
                # throwWarning:"highway=corridor que cambia de nivel: si es una escalera, debe ser highway=steps"
                # assertNoMatch:"way highway=corridor level=-1"
                # assertMatch:"way highway=corridor level=0-0.5"
                # assertMatch:"way highway=corridor level=0;1"
                # assertNoMatch:"way highway=corridor level=1"
                err.append({'class': 90321, 'subclass': 0, 'text': {'en': 'highway=corridor que cambia de nivel: si es una escalera, debe ser highway=steps'}})

        # way[highway=~/^(corridor|footway|steps|path|elevator)$/][repeat_on]
        if ('highway' in keys and 'repeat_on' in keys):
            match = False
            if not match:
                capture_tags = {}
                try: match = ((mapcss.regexp_test(mapcss._value_capture(capture_tags, 0, self.re_7bbd0b00), mapcss._tag_capture(capture_tags, 0, tags, 'highway'))) and (mapcss._tag_capture(capture_tags, 1, tags, 'repeat_on')))
                except mapcss.RuleAbort: pass
            if match:
                # -osmoseTags:list("indoor","highway")
                # -osmoseFix:tr("Dibujar una línea de ruteo por cada piso, cada una con su level, y quitar repeat_on de la línea.")
                # -osmoseDetail:tr("repeat_on sirve para muros, puertas, ventanas y cuartos que se repiten igual en varios pisos, y lo leen los visores indoor. Pero Valhalla y los demás ruteadores no lo leen: para ellos esta línea solo existe en su level.")
                # -osmoseItemClassLevel:"9032/90322/2"
                # -osmoseResource:"https://wiki.openstreetmap.org/wiki/Key:repeat_on"
                # throwWarning:"repeat_on en una línea de ruteo: los ruteadores no lo leen"
                # assertMatch:"way highway=corridor level=1 repeat_on=2"
                # assertNoMatch:"way indoor=room level=1 repeat_on=2"
                err.append({'class': 90322, 'subclass': 0, 'text': {'en': 'repeat_on en una línea de ruteo: los ruteadores no lo leen'}})

        # way[highway=corridor][!level]
        if ('highway' in keys):
            match = False
            if not match:
                capture_tags = {}
                try: match = ((mapcss._tag_capture(capture_tags, 0, tags, 'highway') == mapcss._value_capture(capture_tags, 0, 'corridor')) and (not mapcss._tag_capture(capture_tags, 1, tags, 'level')))
                except mapcss.RuleAbort: pass
            if match:
                # -osmoseTags:list("indoor","highway")
                # -osmoseFix:tr("Agregar level=* (0 para el primer piso, según Simple Indoor Tagging; level:ref para el nombre que usa el edificio).")
                # -osmoseDetail:tr("Sin level, el ruteador y los visores indoor no saben en qué piso está el pasillo.")
                # -osmoseItemClassLevel:"9032/90323/3"
                # -osmoseResource:"https://wiki.openstreetmap.org/wiki/Simple_Indoor_Tagging"
                # throwWarning:"highway=corridor sin level"
                # assertNoMatch:"way highway=corridor level=0"
                # assertMatch:"way highway=corridor"
                err.append({'class': 90323, 'subclass': 0, 'text': {'en': 'highway=corridor sin level'}})

        # way[indoor=~/^(room|corridor|area)$/]!:closed
        if ('indoor' in keys):
            match = False
            if not match:
                capture_tags = {}
                try: match = ((mapcss.regexp_test(mapcss._value_capture(capture_tags, 0, self.re_7b29700c), mapcss._tag_capture(capture_tags, 0, tags, 'indoor'))) and (nds[0] != nds[-1]))
                except mapcss.RuleAbort: pass
            if match:
                # -osmoseTags:list("indoor","geom")
                # -osmoseFix:tr("Si es el camino por donde se camina, cambiar a highway=corridor con level. Si es el espacio, cerrar el área. Si es una línea vieja que sobra, borrarla.")
                # -osmoseDetail:tr("indoor=room, corridor y area describen espacios, así que van en áreas cerradas. Una línea abierta con estas etiquetas no la dibuja ningún visor indoor y no sirve para rutear.")
                # -osmoseItemClassLevel:"9032/90324/2"
                # -osmoseResource:"https://wiki.openstreetmap.org/wiki/Simple_Indoor_Tagging"
                # throwWarning:"indoor=room, corridor o area en una línea abierta: debe ser un área cerrada"
                err.append({'class': 90324, 'subclass': 0, 'text': {'en': 'indoor=room, corridor o area en una línea abierta: debe ser un área cerrada'}})

        # way[highway=steps][indoor=yes][level][level!~/;|[0-9]-/]
        # way[highway=steps][level=~/\./][level!~/;|[0-9]-/]
        if ('highway' in keys and 'indoor' in keys and 'level' in keys) or ('highway' in keys and 'level' in keys):
            match = False
            if not match:
                capture_tags = {}
                try: match = ((mapcss._tag_capture(capture_tags, 0, tags, 'highway') == mapcss._value_capture(capture_tags, 0, 'steps')) and (mapcss._tag_capture(capture_tags, 1, tags, 'indoor') == mapcss._value_capture(capture_tags, 1, 'yes')) and (mapcss._tag_capture(capture_tags, 2, tags, 'level')) and (not mapcss.regexp_test(mapcss._value_const_capture(capture_tags, 3, self.re_36f21e91, ';|[0-9]-'), mapcss._tag_capture(capture_tags, 3, tags, 'level'))))
                except mapcss.RuleAbort: pass
            if not match:
                capture_tags = {}
                try: match = ((mapcss._tag_capture(capture_tags, 0, tags, 'highway') == mapcss._value_capture(capture_tags, 0, 'steps')) and (mapcss.regexp_test(mapcss._value_capture(capture_tags, 1, self.re_7a5b2736), mapcss._tag_capture(capture_tags, 1, tags, 'level'))) and (not mapcss.regexp_test(mapcss._value_const_capture(capture_tags, 2, self.re_36f21e91, ';|[0-9]-'), mapcss._tag_capture(capture_tags, 2, tags, 'level'))))
                except mapcss.RuleAbort: pass
            if match:
                # -osmoseTags:list("indoor","highway","fix:chair")
                # -osmoseFix:tr("Poner el rango de niveles que une (level=0-0.5, 0.5-1…). Si es el descanso, cambiar a highway=corridor con el level del descanso.")
                # -osmoseDetail:tr("Un tramo de escalera va de un nivel a otro, así que su level debe ser un rango o una lista (por ejemplo 0-0.5 o 0;1). Con un solo nivel, el ruteador no sabe a qué piso lleva. Si es el paso plano de un descanso, no es escalera.")
                # -osmoseItemClassLevel:"9032/90325/3"
                # -osmoseResource:"https://wiki.openstreetmap.org/wiki/Simple_Indoor_Tagging"
                # throwWarning:"highway=steps con un solo level: una escalera une dos niveles"
                # assertNoMatch:"way highway=steps level=0"
                # assertNoMatch:"way highway=steps level=0-0.5"
                # assertMatch:"way highway=steps level=0.5"
                err.append({'class': 90325, 'subclass': 0, 'text': {'en': 'highway=steps con un solo level: una escalera une dos niveles'}})

        return err


from plugins.PluginMapCSS import TestPluginMapcss


class Test(TestPluginMapcss):
    def test(self):
        n = Ac3_indoor(None)
        class _config:
            options = {"country": None, "language": None}
        class father:
            config = _config()
        n.father = father()
        n.init(None)
        data = {'id': 0, 'lat': 0, 'lon': 0}

        self.check_not_err(n.way(data, {'highway': 'corridor', 'level': '-1'}, [0]), expected={'class': 90321, 'subclass': 0})
        self.check_err(n.way(data, {'highway': 'corridor', 'level': '0-0.5'}, [0]), expected={'class': 90321, 'subclass': 0})
        self.check_err(n.way(data, {'highway': 'corridor', 'level': '0;1'}, [0]), expected={'class': 90321, 'subclass': 0})
        self.check_not_err(n.way(data, {'highway': 'corridor', 'level': '1'}, [0]), expected={'class': 90321, 'subclass': 0})
        self.check_err(n.way(data, {'highway': 'corridor', 'level': '1', 'repeat_on': '2'}, [0]), expected={'class': 90322, 'subclass': 0})
        self.check_not_err(n.way(data, {'indoor': 'room', 'level': '1', 'repeat_on': '2'}, [0]), expected={'class': 90322, 'subclass': 0})
        self.check_not_err(n.way(data, {'highway': 'corridor', 'level': '0'}, [0]), expected={'class': 90323, 'subclass': 0})
        self.check_err(n.way(data, {'highway': 'corridor'}, [0]), expected={'class': 90323, 'subclass': 0})
        self.check_not_err(n.way(data, {'highway': 'steps', 'level': '0'}, [0]), expected={'class': 90325, 'subclass': 0})
        self.check_not_err(n.way(data, {'highway': 'steps', 'level': '0-0.5'}, [0]), expected={'class': 90325, 'subclass': 0})
        self.check_err(n.way(data, {'highway': 'steps', 'level': '0.5'}, [0]), expected={'class': 90325, 'subclass': 0})
