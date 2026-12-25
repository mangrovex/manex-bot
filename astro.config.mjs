import { defineConfig } from 'astro/config';
import starlight from '@astrojs/starlight';
export default defineConfig({
 site: 'https://mangrovex.github.io',
 base: '/manex-bot',
 trailingSlash: 'always',
 integrations: [starlight({
  title:'manex-bot 9369',
  favicon:'/favicon.png',
  logo:{src:'./src/assets/logo.webp'},
  defaultLocale:'root',
  locales:{root:{label:'Español',lang:'es'}},
  components:{Footer:'./src/components/Footer.astro'},
  head:[{tag:'link',attrs:{rel:'stylesheet',href:'https://mangrovex.github.io/mangrovex-typeface/mangrovex.css'}}],
  customCss:['./src/styles/brand.css'],
  sidebar:[
   {label:'Proyecto',items:[{label:'Inicio',slug:''},{label:'Bitácora',slug:'bitacora'},{label:'Roadmap',slug:'roadmap'}]},
   {label:'Ingeniería',items:[{label:'Arquitectura',slug:'arquitectura'},{label:'Diseño mecánico',slug:'mecanica'},{label:'Electrónica',slug:'electronica'},{label:'Inteligencia artificial',slug:'ia'},{label:'Integración Odoo',slug:'odoo'},{label:'Seguridad',slug:'seguridad'}]},
   {label:'Recursos',items:[{label:'Galería',slug:'galeria'},{label:'Descargas',slug:'descargas'},{label:'Cómo contribuir',slug:'contribuir'}]}
  ]
 })]
});
