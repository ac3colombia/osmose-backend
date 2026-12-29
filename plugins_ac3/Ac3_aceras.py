import modules.mapcss_lib as mapcss
import regex as re # noqa

from plugins.Plugin import with_options # noqa
from plugins.PluginMapCSS import PluginMapCSS


class Ac3_aceras(PluginMapCSS):
    # ------------------------------- IMPORTANT -------------------------------
    # This file is generated automatically and should not be modified directly.
    # Instead, modify the source mapcss file and regenerate this Python script.
    # -------------------------------------------------------------------------



    def init(self, logger):
        super().init(logger)
        tags = capture_tags = {} # noqa
        self.errors[90311] = self.def_class(item = 9031, level = 2, tags = mapcss.list_('highway', 'footway', 'fix:chair'), title = {'en': 'crossing=traffic_signals quedó obsoleto (dic-2026): usar crossing:signals=yes'}, detail = {'en': 'En diciembre de 2026 OSM aprobó limpiar los valores de crossing. crossing=traffic_signals se reemplaza por crossing:signals=yes, que solo dice si hay semáforo. La pintura del cruce va aparte, en crossing:markings.'}, fix = {'en': 'Aplicar la corrección automática: agrega crossing:signals=yes y quita crossing. Si el cruce tiene pintura, agregar crossing:markings=zebra o lines; si no tiene, crossing:markings=no.'}, resource = 'https://wiki.openstreetmap.org/wiki/Key:crossing')
        self.errors[90312] = self.def_class(item = 9031, level = 2, tags = mapcss.list_('highway', 'footway', 'fix:survey'), title = mapcss.tr('{0} quedó obsoleto (dic-2026): usar crossing:signals y crossing:markings', mapcss._tag_uncapture(capture_tags, '{0.tag}')), detail = {'en': 'Valores como marked, zebra, island, toucan o pelican mezclaban varias cosas en una sola etiqueta. Ahora se separan: crossing:signals dice si hay semáforo y crossing:markings dice qué pintura tiene. Una isla de refugio va con crossing:island=yes.'}, fix = {'en': 'Reemplazar por crossing:signals=yes o no y crossing:markings=zebra, lines, yes o no, según lo que se vea, y quitar crossing. No hay corrección automática porque depende de lo que hay en el sitio.'}, resource = 'https://wiki.openstreetmap.org/wiki/Key:crossing')
        self.errors[90313] = self.def_class(item = 9031, level = 3, tags = mapcss.list_('highway', 'footway', 'fix:survey'), title = {'en': 'Cruce sin crossing:signals ni crossing:markings: ¿tiene semáforo? ¿tiene cebra o líneas?'}, detail = {'en': 'El cruce está mapeado, pero no dice si tiene semáforo ni si tiene pintura. Esos dos datos los usan las apps de rutas a pie y en silla de ruedas.'}, fix = {'en': 'Mirar en terreno o en fotos de calle (Mapillary, Panoramax) y agregar crossing:signals=yes o no, y crossing:markings=zebra, lines o no.'}, trap = {'en': 'Las imágenes pueden ser viejas: la pintura se borra o se repinta. Ante la duda, verificar en terreno.'}, resource = 'https://wiki.openstreetmap.org/wiki/Key:crossing')
        self.errors[90314] = self.def_class(item = 9031, level = 2, tags = mapcss.list_('highway', 'fix:chair'), title = {'en': 'kerb:height debe ser un número en metros con punto, por ejemplo 0.15'}, detail = {'en': 'kerb:height va en metros, con punto decimal y sin unidad. Las apps de accesibilidad leen ese número para saber si una silla de ruedas pasa.'}, fix = {'en': 'Escribir solo el número en metros: 15 cm = 0.15; 3 cm = 0.03. Sin «cm» y con punto, no coma.'}, resource = 'https://wiki.openstreetmap.org/wiki/Key:kerb')
        self.errors[90315] = self.def_class(item = 9031, level = 2, tags = mapcss.list_('highway', 'fix:chair'), title = {'en': 'kerb:height mayor que 1 m: ¿se escribió en centímetros? Va en metros: 15 cm = 0.15'}, detail = {'en': 'Un bordillo de más de 1 metro no es realista: casi seguro la altura se escribió en centímetros.'}, fix = {'en': 'Pasar a metros: 15 se escribe 0.15. Si de verdad mide más de 1 m, probablemente no es un bordillo sino un muro (barrier=retaining_wall).'}, resource = 'https://wiki.openstreetmap.org/wiki/Key:kerb')
        self.errors[90316] = self.def_class(item = 9031, level = 3, tags = mapcss.list_('highway', 'fix:survey'), title = {'en': 'Bordillo (barrier=kerb) sin tipo: kerb=lowered, raised o flush'}, detail = {'en': 'Sin el tipo de bordillo no se sabe si una silla de ruedas, un coche de bebé o una patineta puede pasar. Es el dato más importante del bordillo para la accesibilidad.'}, fix = {'en': 'Agregar kerb=flush (al ras, unos 0 cm), kerb=lowered (rebajado, hasta unos 3 cm) o kerb=raised (alto, más de 3 cm). Si la silla de ruedas pasa con dificultad, agregar wheelchair=limited. Si se puede medir, agregar kerb:height en metros.'}, trap = {'en': 'Lo que manda es si la silla pasa o no, más que los centímetros exactos.'}, resource = 'https://wiki.openstreetmap.org/wiki/Key:kerb')
        self.errors[90317] = self.def_class(item = 9031, level = 2, tags = mapcss.list_('highway', 'fix:chair'), title = {'en': 'sidewalk=none quedó obsoleto: usar sidewalk=no'}, detail = {'en': 'sidewalk=none ya no se usa. Para decir que la vía no tiene acera, el valor es sidewalk=no.'}, fix = {'en': 'Aplicar la corrección automática. Si la acera está dibujada aparte (footway=sidewalk), usar sidewalk=separate.'}, resource = 'https://wiki.openstreetmap.org/wiki/Key:sidewalk')
        self.errors[90318] = self.def_class(item = 9031, level = 2, tags = mapcss.list_('highway', 'footway', 'fix:chair'), title = {'en': 'crossing=uncontrolled quedó obsoleto (dic-2026): usar crossing:signals=no (y crossing:markings si tiene demarcación)'}, detail = {'en': 'crossing=uncontrolled se usaba para cruces sin semáforo. Desde diciembre de 2026 eso se dice con crossing:signals=no.'}, fix = {'en': 'Aplicar la corrección automática. Si el cruce tiene pintura, agregar crossing:markings=zebra o lines.'}, resource = 'https://wiki.openstreetmap.org/wiki/Key:crossing')
        self.errors[90319] = self.def_class(item = 9031, level = 2, tags = mapcss.list_('highway', 'footway', 'fix:chair'), title = {'en': 'crossing=unmarked quedó obsoleto (dic-2026): usar crossing:markings=no'}, detail = {'en': 'crossing=unmarked se usaba para cruces sin pintura. Desde diciembre de 2026 eso se dice con crossing:markings=no.'}, fix = {'en': 'Aplicar la corrección automática. Si se sabe, agregar también crossing:signals=yes o no (si hay semáforo).'}, resource = 'https://wiki.openstreetmap.org/wiki/Key:crossing')

        self.re_18097ebe = re.compile(r'^(traffic_signals|uncontrolled|unmarked|marked|zebra|island|toucan|pelican|puffin|pegasus|tiger)$')
        self.re_2cf72c3f = re.compile(r'^(marked|zebra|island|toucan|pelican|puffin|pegasus|tiger)$')
        self.re_7b6ab25b = re.compile(r'^[0-9]+(\.[0-9]+)?$')


    def node(self, data, tags):
        capture_tags = {}
        keys = tags.keys()
        err = []


        # node[highway=crossing][crossing=traffic_signals][!"crossing:signals"]
        if ('crossing' in keys and 'highway' in keys):
            match = False
            if not match:
                capture_tags = {}
                try: match = ((mapcss._tag_capture(capture_tags, 0, tags, 'highway') == mapcss._value_capture(capture_tags, 0, 'crossing')) and (mapcss._tag_capture(capture_tags, 1, tags, 'crossing') == mapcss._value_capture(capture_tags, 1, 'traffic_signals')) and (not mapcss._tag_capture(capture_tags, 2, tags, 'crossing:signals')))
                except mapcss.RuleAbort: pass
            if match:
                # -osmoseTags:list("highway","footway","fix:chair")
                # -osmoseItemClassLevel:"9031/90311/2"
                # throwWarning:"crossing=traffic_signals quedó obsoleto (dic-2026): usar crossing:signals=yes"
                # fixRemove:"crossing"
                # fixAdd:"crossing:signals=yes"
                # assertNoMatch:"node highway=crossing crossing:signals=yes"
                # assertMatch:"node highway=crossing crossing=traffic_signals"
                err.append({'class': 90311, 'subclass': 0, 'text': {'en': 'crossing=traffic_signals quedó obsoleto (dic-2026): usar crossing:signals=yes'}, 'allow_fix_override': True, 'fix': {
                    '+': dict([
                    ['crossing:signals','yes']]),
                    '-': ([
                    'crossing'])
                }})

        # node[highway=crossing][crossing=uncontrolled][!"crossing:signals"]
        if ('crossing' in keys and 'highway' in keys):
            match = False
            if not match:
                capture_tags = {}
                try: match = ((mapcss._tag_capture(capture_tags, 0, tags, 'highway') == mapcss._value_capture(capture_tags, 0, 'crossing')) and (mapcss._tag_capture(capture_tags, 1, tags, 'crossing') == mapcss._value_capture(capture_tags, 1, 'uncontrolled')) and (not mapcss._tag_capture(capture_tags, 2, tags, 'crossing:signals')))
                except mapcss.RuleAbort: pass
            if match:
                # -osmoseTags:list("highway","footway","fix:chair")
                # -osmoseItemClassLevel:"9031/90318/2"
                # throwWarning:"crossing=uncontrolled quedó obsoleto (dic-2026): usar crossing:signals=no (y crossing:markings si tiene demarcación)"
                # fixRemove:"crossing"
                # fixAdd:"crossing:signals=no"
                # assertMatch:"node highway=crossing crossing=uncontrolled"
                err.append({'class': 90318, 'subclass': 0, 'text': {'en': 'crossing=uncontrolled quedó obsoleto (dic-2026): usar crossing:signals=no (y crossing:markings si tiene demarcación)'}, 'allow_fix_override': True, 'fix': {
                    '+': dict([
                    ['crossing:signals','no']]),
                    '-': ([
                    'crossing'])
                }})

        # node[highway=crossing][crossing=unmarked][!"crossing:markings"]
        if ('crossing' in keys and 'highway' in keys):
            match = False
            if not match:
                capture_tags = {}
                try: match = ((mapcss._tag_capture(capture_tags, 0, tags, 'highway') == mapcss._value_capture(capture_tags, 0, 'crossing')) and (mapcss._tag_capture(capture_tags, 1, tags, 'crossing') == mapcss._value_capture(capture_tags, 1, 'unmarked')) and (not mapcss._tag_capture(capture_tags, 2, tags, 'crossing:markings')))
                except mapcss.RuleAbort: pass
            if match:
                # -osmoseTags:list("highway","footway","fix:chair")
                # -osmoseItemClassLevel:"9031/90319/2"
                # throwWarning:"crossing=unmarked quedó obsoleto (dic-2026): usar crossing:markings=no"
                # fixRemove:"crossing"
                # fixAdd:"crossing:markings=no"
                # assertMatch:"node highway=crossing crossing=unmarked"
                err.append({'class': 90319, 'subclass': 0, 'text': {'en': 'crossing=unmarked quedó obsoleto (dic-2026): usar crossing:markings=no'}, 'allow_fix_override': True, 'fix': {
                    '+': dict([
                    ['crossing:markings','no']]),
                    '-': ([
                    'crossing'])
                }})

        # node[highway=crossing][crossing=~/^(marked|zebra|island|toucan|pelican|puffin|pegasus|tiger)$/]
        if ('crossing' in keys and 'highway' in keys):
            match = False
            if not match:
                capture_tags = {}
                try: match = ((mapcss._tag_capture(capture_tags, 0, tags, 'highway') == mapcss._value_capture(capture_tags, 0, 'crossing')) and (mapcss.regexp_test(mapcss._value_capture(capture_tags, 1, self.re_2cf72c3f), mapcss._tag_capture(capture_tags, 1, tags, 'crossing'))))
                except mapcss.RuleAbort: pass
            if match:
                # -osmoseTags:list("highway","footway","fix:survey")
                # -osmoseItemClassLevel:"9031/90312/2"
                # throwWarning:tr("{0} quedó obsoleto (dic-2026): usar crossing:signals y crossing:markings","{0.tag}")
                # assertNoMatch:"node highway=crossing crossing=informal"
                # assertMatch:"node highway=crossing crossing=zebra"
                err.append({'class': 90312, 'subclass': 0, 'text': mapcss.tr('{0} quedó obsoleto (dic-2026): usar crossing:signals y crossing:markings', mapcss._tag_uncapture(capture_tags, '{0.tag}'))})

        # node[highway=crossing][!crossing][!"crossing:signals"][!"crossing:markings"]
        if ('highway' in keys):
            match = False
            if not match:
                capture_tags = {}
                try: match = ((mapcss._tag_capture(capture_tags, 0, tags, 'highway') == mapcss._value_capture(capture_tags, 0, 'crossing')) and (not mapcss._tag_capture(capture_tags, 1, tags, 'crossing')) and (not mapcss._tag_capture(capture_tags, 2, tags, 'crossing:signals')) and (not mapcss._tag_capture(capture_tags, 3, tags, 'crossing:markings')))
                except mapcss.RuleAbort: pass
            if match:
                # -osmoseTags:list("highway","footway","fix:survey")
                # -osmoseItemClassLevel:"9031/90313/3"
                # throwOther:"Cruce sin crossing:signals ni crossing:markings: ¿tiene semáforo? ¿tiene cebra o líneas?"
                # assertNoMatch:"node highway=crossing crossing:markings=zebra"
                # assertMatch:"node highway=crossing"
                err.append({'class': 90313, 'subclass': 0, 'text': {'en': 'Cruce sin crossing:signals ni crossing:markings: ¿tiene semáforo? ¿tiene cebra o líneas?'}})

        # *["kerb:height"]["kerb:height"!~/^[0-9]+(\.[0-9]+)?$/]
        if ('kerb:height' in keys):
            match = False
            if not match:
                capture_tags = {}
                try: match = ((mapcss._tag_capture(capture_tags, 0, tags, 'kerb:height')) and (not mapcss.regexp_test(mapcss._value_const_capture(capture_tags, 1, self.re_7b6ab25b, '^[0-9]+(\\.[0-9]+)?$'), mapcss._tag_capture(capture_tags, 1, tags, 'kerb:height'))))
                except mapcss.RuleAbort: pass
            if match:
                # -osmoseTags:list("highway","fix:chair")
                # -osmoseItemClassLevel:"9031/90314/2"
                # throwWarning:"kerb:height debe ser un número en metros con punto, por ejemplo 0.15"
                # assertNoMatch:"node kerb:height=0.15"
                # assertMatch:"node kerb:height=15cm"
                err.append({'class': 90314, 'subclass': 0, 'text': {'en': 'kerb:height debe ser un número en metros con punto, por ejemplo 0.15'}})

        # *["kerb:height"]["kerb:height"=~/^[0-9]+(\.[0-9]+)?$/]["kerb:height">1]
        if ('kerb:height' in keys):
            match = False
            if not match:
                capture_tags = {}
                try: match = ((mapcss._tag_capture(capture_tags, 0, tags, 'kerb:height')) and (mapcss.regexp_test(mapcss._value_capture(capture_tags, 1, self.re_7b6ab25b), mapcss._tag_capture(capture_tags, 1, tags, 'kerb:height'))) and (mapcss._tag_capture(capture_tags, 2, tags, 'kerb:height') > mapcss._value_capture(capture_tags, 2, 1)))
                except mapcss.RuleAbort: pass
            if match:
                # -osmoseTags:list("highway","fix:chair")
                # -osmoseItemClassLevel:"9031/90315/2"
                # throwError:"kerb:height mayor que 1 m: ¿se escribió en centímetros? Va en metros: 15 cm = 0.15"
                # assertNoMatch:"node kerb:height=0.15"
                # assertMatch:"node kerb:height=15"
                err.append({'class': 90315, 'subclass': 0, 'text': {'en': 'kerb:height mayor que 1 m: ¿se escribió en centímetros? Va en metros: 15 cm = 0.15'}})

        # node[barrier=kerb][!kerb]
        if ('barrier' in keys):
            match = False
            if not match:
                capture_tags = {}
                try: match = ((mapcss._tag_capture(capture_tags, 0, tags, 'barrier') == mapcss._value_capture(capture_tags, 0, 'kerb')) and (not mapcss._tag_capture(capture_tags, 1, tags, 'kerb')))
                except mapcss.RuleAbort: pass
            if match:
                # -osmoseTags:list("highway","fix:survey")
                # -osmoseItemClassLevel:"9031/90316/3"
                # throwOther:"Bordillo (barrier=kerb) sin tipo: kerb=lowered, raised o flush"
                # assertNoMatch:"node barrier=kerb kerb=lowered"
                # assertMatch:"node barrier=kerb"
                err.append({'class': 90316, 'subclass': 0, 'text': {'en': 'Bordillo (barrier=kerb) sin tipo: kerb=lowered, raised o flush'}})

        return err

    def way(self, data, tags, nds):
        capture_tags = {}
        keys = tags.keys()
        err = []


        # way[footway=crossing][crossing=~/^(traffic_signals|uncontrolled|unmarked|marked|zebra|island|toucan|pelican|puffin|pegasus|tiger)$/]
        if ('crossing' in keys and 'footway' in keys):
            match = False
            if not match:
                capture_tags = {}
                try: match = ((mapcss._tag_capture(capture_tags, 0, tags, 'footway') == mapcss._value_capture(capture_tags, 0, 'crossing')) and (mapcss.regexp_test(mapcss._value_capture(capture_tags, 1, self.re_18097ebe), mapcss._tag_capture(capture_tags, 1, tags, 'crossing'))))
                except mapcss.RuleAbort: pass
            if match:
                # -osmoseTags:list("highway","footway","fix:survey")
                # -osmoseItemClassLevel:"9031/90312/2"
                # throwWarning:tr("{0} quedó obsoleto (dic-2026): usar crossing:signals y crossing:markings","{0.tag}")
                # assertMatch:"way footway=crossing crossing=marked"
                err.append({'class': 90312, 'subclass': 0, 'text': mapcss.tr('{0} quedó obsoleto (dic-2026): usar crossing:signals y crossing:markings', mapcss._tag_uncapture(capture_tags, '{0.tag}'))})

        # *["kerb:height"]["kerb:height"!~/^[0-9]+(\.[0-9]+)?$/]
        if ('kerb:height' in keys):
            match = False
            if not match:
                capture_tags = {}
                try: match = ((mapcss._tag_capture(capture_tags, 0, tags, 'kerb:height')) and (not mapcss.regexp_test(mapcss._value_const_capture(capture_tags, 1, self.re_7b6ab25b, '^[0-9]+(\\.[0-9]+)?$'), mapcss._tag_capture(capture_tags, 1, tags, 'kerb:height'))))
                except mapcss.RuleAbort: pass
            if match:
                # -osmoseTags:list("highway","fix:chair")
                # -osmoseItemClassLevel:"9031/90314/2"
                # throwWarning:"kerb:height debe ser un número en metros con punto, por ejemplo 0.15"
                err.append({'class': 90314, 'subclass': 0, 'text': {'en': 'kerb:height debe ser un número en metros con punto, por ejemplo 0.15'}})

        # *["kerb:height"]["kerb:height"=~/^[0-9]+(\.[0-9]+)?$/]["kerb:height">1]
        if ('kerb:height' in keys):
            match = False
            if not match:
                capture_tags = {}
                try: match = ((mapcss._tag_capture(capture_tags, 0, tags, 'kerb:height')) and (mapcss.regexp_test(mapcss._value_capture(capture_tags, 1, self.re_7b6ab25b), mapcss._tag_capture(capture_tags, 1, tags, 'kerb:height'))) and (mapcss._tag_capture(capture_tags, 2, tags, 'kerb:height') > mapcss._value_capture(capture_tags, 2, 1)))
                except mapcss.RuleAbort: pass
            if match:
                # -osmoseTags:list("highway","fix:chair")
                # -osmoseItemClassLevel:"9031/90315/2"
                # throwError:"kerb:height mayor que 1 m: ¿se escribió en centímetros? Va en metros: 15 cm = 0.15"
                err.append({'class': 90315, 'subclass': 0, 'text': {'en': 'kerb:height mayor que 1 m: ¿se escribió en centímetros? Va en metros: 15 cm = 0.15'}})

        # way[sidewalk=none]
        if ('sidewalk' in keys):
            match = False
            if not match:
                capture_tags = {}
                try: match = ((mapcss._tag_capture(capture_tags, 0, tags, 'sidewalk') == mapcss._value_capture(capture_tags, 0, 'none')))
                except mapcss.RuleAbort: pass
            if match:
                # -osmoseTags:list("highway","fix:chair")
                # -osmoseItemClassLevel:"9031/90317/2"
                # throwWarning:"sidewalk=none quedó obsoleto: usar sidewalk=no"
                # fixAdd:"sidewalk=no"
                # assertMatch:"way highway=residential sidewalk=none"
                err.append({'class': 90317, 'subclass': 0, 'text': {'en': 'sidewalk=none quedó obsoleto: usar sidewalk=no'}, 'allow_fix_override': True, 'fix': {
                    '+': dict([
                    ['sidewalk','no']])
                }})

        return err

    def relation(self, data, tags, members):
        capture_tags = {}
        keys = tags.keys()
        err = []


        # *["kerb:height"]["kerb:height"!~/^[0-9]+(\.[0-9]+)?$/]
        if ('kerb:height' in keys):
            match = False
            if not match:
                capture_tags = {}
                try: match = ((mapcss._tag_capture(capture_tags, 0, tags, 'kerb:height')) and (not mapcss.regexp_test(mapcss._value_const_capture(capture_tags, 1, self.re_7b6ab25b, '^[0-9]+(\\.[0-9]+)?$'), mapcss._tag_capture(capture_tags, 1, tags, 'kerb:height'))))
                except mapcss.RuleAbort: pass
            if match:
                # -osmoseTags:list("highway","fix:chair")
                # -osmoseItemClassLevel:"9031/90314/2"
                # throwWarning:"kerb:height debe ser un número en metros con punto, por ejemplo 0.15"
                err.append({'class': 90314, 'subclass': 0, 'text': {'en': 'kerb:height debe ser un número en metros con punto, por ejemplo 0.15'}})

        # *["kerb:height"]["kerb:height"=~/^[0-9]+(\.[0-9]+)?$/]["kerb:height">1]
        if ('kerb:height' in keys):
            match = False
            if not match:
                capture_tags = {}
                try: match = ((mapcss._tag_capture(capture_tags, 0, tags, 'kerb:height')) and (mapcss.regexp_test(mapcss._value_capture(capture_tags, 1, self.re_7b6ab25b), mapcss._tag_capture(capture_tags, 1, tags, 'kerb:height'))) and (mapcss._tag_capture(capture_tags, 2, tags, 'kerb:height') > mapcss._value_capture(capture_tags, 2, 1)))
                except mapcss.RuleAbort: pass
            if match:
                # -osmoseTags:list("highway","fix:chair")
                # -osmoseItemClassLevel:"9031/90315/2"
                # throwError:"kerb:height mayor que 1 m: ¿se escribió en centímetros? Va en metros: 15 cm = 0.15"
                err.append({'class': 90315, 'subclass': 0, 'text': {'en': 'kerb:height mayor que 1 m: ¿se escribió en centímetros? Va en metros: 15 cm = 0.15'}})

        return err


from plugins.PluginMapCSS import TestPluginMapcss


class Test(TestPluginMapcss):
    def test(self):
        n = Ac3_aceras(None)
        class _config:
            options = {"country": None, "language": None}
        class father:
            config = _config()
        n.father = father()
        n.init(None)
        data = {'id': 0, 'lat': 0, 'lon': 0}

        self.check_not_err(n.node(data, {'crossing:signals': 'yes', 'highway': 'crossing'}), expected={'class': 90311, 'subclass': 0})
        self.check_err(n.node(data, {'crossing': 'traffic_signals', 'highway': 'crossing'}), expected={'class': 90311, 'subclass': 0})
        self.check_err(n.node(data, {'crossing': 'uncontrolled', 'highway': 'crossing'}), expected={'class': 90318, 'subclass': 0})
        self.check_err(n.node(data, {'crossing': 'unmarked', 'highway': 'crossing'}), expected={'class': 90319, 'subclass': 0})
        self.check_not_err(n.node(data, {'crossing': 'informal', 'highway': 'crossing'}), expected={'class': 90312, 'subclass': 0})
        self.check_err(n.node(data, {'crossing': 'zebra', 'highway': 'crossing'}), expected={'class': 90312, 'subclass': 0})
        self.check_not_err(n.node(data, {'crossing:markings': 'zebra', 'highway': 'crossing'}), expected={'class': 90313, 'subclass': 0})
        self.check_err(n.node(data, {'highway': 'crossing'}), expected={'class': 90313, 'subclass': 0})
        self.check_not_err(n.node(data, {'kerb:height': '0.15'}), expected={'class': 90314, 'subclass': 0})
        self.check_err(n.node(data, {'kerb:height': '15cm'}), expected={'class': 90314, 'subclass': 0})
        self.check_not_err(n.node(data, {'kerb:height': '0.15'}), expected={'class': 90315, 'subclass': 0})
        self.check_err(n.node(data, {'kerb:height': '15'}), expected={'class': 90315, 'subclass': 0})
        self.check_not_err(n.node(data, {'barrier': 'kerb', 'kerb': 'lowered'}), expected={'class': 90316, 'subclass': 0})
        self.check_err(n.node(data, {'barrier': 'kerb'}), expected={'class': 90316, 'subclass': 0})
        self.check_err(n.way(data, {'crossing': 'marked', 'footway': 'crossing'}, [0]), expected={'class': 90312, 'subclass': 0})
        self.check_err(n.way(data, {'highway': 'residential', 'sidewalk': 'none'}, [0]), expected={'class': 90317, 'subclass': 0})
